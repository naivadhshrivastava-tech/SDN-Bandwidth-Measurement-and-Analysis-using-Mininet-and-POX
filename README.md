# SDN Bandwidth Measurement and Analysis using Mininet and POX

## Overview

This project demonstrates the implementation of a Software Defined Networking (SDN) environment using Mininet and the POX controller. The objective is to analyze network behavior, measure bandwidth, and illustrate how centralized control enables dynamic and programmable networking.

---

## Objectives

* To understand the concept of SDN and separation of control and data planes
* To implement a virtual network using Mininet
* To configure a POX controller for packet forwarding
* To measure network bandwidth using iperf
* To simulate real-world conditions using traffic control (tc)
* To demonstrate scalability with multiple hosts

---

## Tools and Technologies

* Mininet (Network Emulator)
* POX Controller (SDN Controller)
* OpenFlow Protocol
* iperf (Bandwidth Measurement Tool)
* Linux / WSL

---

## Network Topology

The network consists of multiple hosts connected to a single OpenFlow switch, which is controlled by a centralized POX controller.

Example (3-host topology):

h1 -----
\
s1 ----- Controller
/
h2 -----
\
h3

---

## Setup and Execution

### Step 1: Start POX Controller

```bash
cd /mnt/c/Users/1gin/pox
./pox.py forwarding.l2_learning
```

### Step 2: Clean Previous Mininet State

```bash
sudo mn -c
```

### Step 3: Start Mininet (3 Hosts)

```bash
sudo mn --topo single,3 --controller=remote
```

---

## Testing Connectivity

```bash
pingall
```

Expected result:

```
0% packet loss
```

---

## Bandwidth Measurement

### Run iperf Test (h1 to h3)

```bash
h3 iperf -s &
h1 iperf -c h3
```

---

## Bandwidth Control (Optional)

### Start Mininet with Bandwidth Limit

```bash
sudo mn --topo single,3 --link tc,bw=10 --controller=remote
```

### Run iperf Again

```bash
h3 iperf -s &
h1 iperf -c h3
```

Expected result:

* Approximately 9–10 Mbps

---

## Results

| Scenario           | Bandwidth   |
| ------------------ | ----------- |
| Without limitation | ~50–60 Mbps |
| With tc (10 Mbps)  | ~9–10 Mbps  |

---

## Key Concepts

* **SDN (Software Defined Networking):** Separation of control plane and data plane
* **POX Controller:** Centralized control logic for network decisions
* **Packet-In Event:** First packet sent from switch to controller
* **Flow Rules:** Instructions installed by controller in switches
* **Mininet:** Virtual network emulator
* **iperf:** Tool for measuring throughput
* **tc:** Tool for traffic control and bandwidth limiting

---

## Observations

* Without bandwidth constraints, Mininet shows high throughput due to virtualization
* Applying traffic control limits bandwidth effectively
* Measured bandwidth closely matches configured values
* Controller dynamically installs flow rules to optimize forwarding
* Network scales efficiently with additional hosts

---

## Conclusion

This project successfully demonstrates the principles of Software Defined Networking using Mininet and POX. It highlights how centralized control enables flexible and programmable network behavior. The experiments confirm that bandwidth can be accurately measured and controlled, making SDN a powerful approach for modern networking.

---

## Future Work

* Implement custom controller logic for traffic filtering or QoS
* Analyze network performance under multiple concurrent flows
* Integrate monitoring tools such as Wireshark
* Extend topology to multi-switch networks

---

## Author

Naivadh Shrivastava
