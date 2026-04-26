from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()
mac_to_port = {}

def _handle_PacketIn(event):
    packet = event.parsed
    dpid = event.connection.dpid

    if not packet.parsed:
        return

    # Initialize switch table
    if dpid not in mac_to_port:
        mac_to_port[dpid] = {}

    # Learn MAC address
    mac_to_port[dpid][packet.src] = event.port

    # SDN LOGIC: Block traffic from h2 ONLY (optional toggle)
    ip_packet = packet.find('ipv4')
    if ip_packet:
        src_ip = str(ip_packet.srcip)

        # Toggle this ON/OFF when needed
        BLOCK_H2 = False   #  CHANGE TO True FOR DEMO

        if BLOCK_H2 and src_ip == "10.0.0.2":
            log.info("Blocking traffic from h2 (10.0.0.2)")
            return  # drop packet

    # Forwarding logic
    if packet.dst in mac_to_port[dpid]:
        out_port = mac_to_port[dpid][packet.dst]
    else:
        out_port = of.OFPP_FLOOD

    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=out_port))
    event.connection.send(msg)

def launch():
    log.info("Final SDN Controller Running")
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
