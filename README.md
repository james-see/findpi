# findpi

## What

Find all the Raspberry Pi devices on your network really fast using multithreading in Python 3.8+ and find them fast. Supports all Raspberry Pi models including Pi 5, Pi 4, Pi 3, Pi Zero 2 W, and more.

## Stats

Ok, so to compare this to just running nmap vs. findpi:

|               | run 1       | run 2       | run 3       | average    |
|---------------|-------------|-------------|-------------|------------|
| nmap v7.80    | 6.007 total | 5.679 total | 4.633 total | 5.44 total |
| findpi v1.2.0 | 2.899 total | 2.682 total | 2.696 total | 2.76 total |

## Why

I was sick of waiting forever for the arp / nmap commands to work single-threaded.

Also, arp only works for devices you have seen previously, so you could easily miss things.

## Features

- **Multi-threaded scanning** for fast network discovery
- **CIDR notation support** - scan any subnet size (e.g., `/24`, `/16`, `/25`)
- **All Raspberry Pi models supported** - Pi 1, 2, 3, 4, 5, Zero, Zero W, Zero 2 W, Pi 400, Compute Module 4/5
- **Modern Python 3.8+** with improved error handling
- **Cross-platform** - works on Linux, macOS, and Windows

## Installation

```bash
# Using uv (recommended)
uv pip install findpi

# Using pip
pip3 install findpi
```

## Usage

`sudo findpi` use multithreading to get the job done.

***NOTE: Must Use SUDO***

The application asks you what ip address or range you want to select. The default tries to figure out your current network and set it as default.

### Examples

```bash
# Scan default network (auto-detected)
sudo findpi

# Scan specific /24 network
sudo findpi
# What net to check? (default 192.168.1.0/24): 192.168.1.0/24

# Scan larger subnet
sudo findpi
# What net to check? (default 192.168.1.0/24): 10.0.0.0/16

# Scan specific IP
sudo findpi
# What net to check? (default 192.168.1.0/24): 10.2.2.113

# Custom thread count
sudo findpi -c 32
```

Output example:
```bash
What network do you want to check? (192.168.1.0/24):
Checking for delicious pi around 192.168.1.0/24...
Found pi: 192.168.1.113
Found pi: 192.168.1.117
Found pi: 192.168.1.119
Found pi: 192.168.1.137
--- 2.45 seconds ---
```

## Supported Raspberry Pi Models

Detection uses all IEEE-registered Raspberry Pi MAC address blocks (MA-L 24-bit, MA-M 28-bit, MA-S 36-bit):

| OUI Prefix | Type | Models |
|------------|------|--------|
| `b8:27:eb` | MA-L | Pi 1, 2, 3, Zero, Zero W |
| `dc:a6:32` | MA-L | Pi 3, Zero W, Pi 5, Zero 2 W |
| `e4:5f:01` | MA-L | Pi 4, 400 |
| `28:cd:c1` | MA-L | Compute Module 4 |
| `2c:cf:67` | MA-L | (legacy / newer blocks) |
| `88:a2:9e` | MA-L | (newer compute modules) |
| `98:fe:54` | MA-L | (older blocks) |
| `d8:3a:dd` | MA-L | (newer blocks) |
| `f0:40:af:9` | MA-M | (extended allocation) |
| `8c:1f:64:34:a` | MA-S | (small assignment) |

Source: [IEEE RAEUI registries](https://standards-oui.ieee.org/) and the [Raspberry Pi MAC address whitepaper](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-003474-WP-3-Changing%20MAC%20addresses.pdf).

## Troubleshooting

1. If you set the threads too high for your system (should be a factor of number of cores) you will start to see timeout errors like the following `QUITTING! dnet: Failed to open device en0`. The mitigation is to lower the number of threads or leave it at the default.

2. For large subnets (like /16), the scan may take a long time. Consider using a smaller subnet or specific IP ranges.

3. If you get permission errors, make sure you're running with sudo or as root.
