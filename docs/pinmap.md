# ESP32-C3FN4 pin map and GPIO budget — CCH-01 rev B

**MCU:** Espressif ESP32-C3FN4, QFN-32 with exposed pad, 4 MB embedded flash.
**Package:** `QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm`, LCSC `C2848860`.
**Status:** **frozen** for rev B. The map below is the net assignment in
`hardware/cch01_design.py` / `hardware/cch01.net`; changing it means changing the schematic.

> Do not reassign a pin without updating the schematic, the netlist, this table and
> `docs/easyeda-change-spec.md` together. GPIO numbers are the ESP32-C3 GPIO numbers; package
> pin numbers are in the first column.

---

## 1. Package pin table

| Pin | Pin name | GPIO | Net | Function | Status |
|---:|---|---|---|---|---|
| 1 | `LNA_IN` | — | `ANT_2G4_MATCH` | 2.4 GHz matching → `L3`/`C75`/`C76` → `RF1` | RF |
| 2 | `VDD3P3` | — | `+3V3` | Digital supply | Power |
| 3 | `VDD3P3` | — | `+3V3` | Digital supply | Power |
| 4 | `GPIO0` | GPIO0 | `I2C_SDA` | I²C data (BME280, RTC, MCP23017) | Used |
| 5 | `GPIO1` | GPIO1 | `I2C_SCL` | I²C clock | Used |
| 6 | `GPIO2` | GPIO2 | `MCP_INT` | MCP23017 INTA interrupt; `R43` 10 kΩ pull-up | **Strapping** (high at boot) |
| 7 | `CHIP_EN` | — | `RESET_N` | `R38` 10 kΩ pull-up, `C74` 1 µF, `SW2` reset | Reset |
| 8 | `GPIO3` | GPIO3 | `RS485_DE` | RS-485 DE + /RE; `R45` 100 kΩ pull-down | Used |
| 9 | `GPIO4` | GPIO4 | `SPI_SCK` | SPI clock | Used |
| 10 | `GPIO5` | GPIO5 | `SPI_MISO` | SPI MISO | Used |
| 11 | `VDD3P3_RTC` | — | `+3V3` | RTC domain supply | Power |
| 12 | `GPIO6` | GPIO6 | `SPI_MOSI` | SPI MOSI | Used |
| 13 | `GPIO7` | GPIO7 | `LTE_UART_TX_3V3` | UART1 TX → level shifter → A7672E RXD | Used |
| 14 | `GPIO8` | GPIO8 | `GPIO8_STRAP` | `R40` 10 kΩ pull-up | **Strapping** (high at boot) |
| 15 | `GPIO9` | GPIO9 | `BOOT_N` | `R39` 10 kΩ pull-up, `SW3` BOOT to GND | **BOOT strapping** |
| 16 | `GPIO10` | GPIO10 | `LTE_UART_RX_3V3` | UART1 RX ← level shifter ← A7672E TXD | Used |
| 17 | `VDD3P3_CPU` | — | `+3V3` | CPU supply | Power |
| 18 | `VDD_SPI` | — | `VDD_SPI_DEC` | `C71` 1 µF to GND only | Internal flash — decouple only |
| 19 | `GPIO12` | — | — | Internal flash `SPIHD` | **Not available** |
| 20 | `GPIO13` | — | — | Internal flash `SPIWP` | **Not available** |
| 21 | `GPIO14` | — | — | Internal flash `SPICS0` | **Not available** |
| 22 | `GPIO15` | — | — | Internal flash `SPICLK` | **Not available** |
| 23 | `GPIO16` | — | — | Internal flash `SPID` | **Not available** |
| 24 | `GPIO17` | — | — | Internal flash `SPIQ` | **Not available** |
| 25 | `GPIO18` | GPIO18 | `USB_DM` | Native USB D− | **USB — fixed** |
| 26 | `GPIO19` | GPIO19 | `USB_DP` | Native USB D+ | **USB — fixed** |
| 27 | `GPIO20` | GPIO20 | `RS485_RXD` | UART0 RX ← ADM2587E RXD | Used |
| 28 | `GPIO21` | GPIO21 | `RS485_TXD` | UART0 TX → ADM2587E TXD | Used |
| 29 | `XTAL_N` | — | `XTAL_N` | `X1` 40 MHz, `C73` 15 pF | Crystal |
| 30 | `XTAL_P` | — | `XTAL_P` | `X1` 40 MHz, `C72` 15 pF | Crystal |
| 31 | `VDDA` | — | `VDDA_3V3` | `L7` ferrite + `C69`/`C70` | Power / RF |
| 32 | `VDDA` | — | `VDDA_3V3` | `L7` ferrite + `C69`/`C70` | Power / RF |
| 33 | `GND` (EP) | — | `GND` | Thermal pad | Ground |

---

## 2. Allocation by function

| Function | Pins | Net(s) | Notes |
|---|---|---|---|
| I²C | GPIO0, GPIO1 | `I2C_SDA`, `I2C_SCL` | 4.7 kΩ pull-ups `R41`/`R42`; BME280 0x76, RV-3032-C7 0x51, MCP23017 0x20 |
| SPI | GPIO4, GPIO5, GPIO6 | `SPI_SCK`, `SPI_MISO`, `SPI_MOSI` | Shared by 4× MAX31865 + W25Q128 |
| UART0 → RS-485 | GPIO20, GPIO21 | `RS485_RXD`, `RS485_TXD` | 3.3 V logic to ADM2587E |
| UART1 → LTE | GPIO7, GPIO10 | `LTE_UART_TX_3V3`, `LTE_UART_RX_3V3` | Through TXS0108E to 1.8 V modem |
| RS-485 direction | GPIO3 | `RS485_DE` | DE + /RE tied; 100 kΩ pull-down = disabled at boot |
| MCP23017 interrupt | GPIO2 | `MCP_INT` | INTA; 10 kΩ pull-up |
| USB | GPIO18, GPIO19 | `USB_DM`, `USB_DP` | Native USB Serial/JTAG |
| Reset | CHIP_EN | `RESET_N` | `SW2`, `R38`, `C74` |
| BOOT | GPIO9 | `BOOT_N` | `SW3`, `R39` |
| 2.4 GHz RF | LNA_IN | `ANT_2G4_MATCH` | `L3`/`C75`/`C76` → `RF1` |
| Crystal | XTAL_N, XTAL_P | `XTAL_N`, `XTAL_P` | 40 MHz, 15 pF loads, no series inductor |

---

## 3. MCP23017 allocation (`U16`, I²C 0x20)

`A0`/`A1`/`A2` tied to GND → address `0x20`. `INTA` → `MCP_INT`. `INTB` is left **no-connect**
(both interrupt outputs default to active driver; tying them together would short two outputs).
`/RESET` is pulled up by `R55` 10 kΩ.

| Port | Pin | Net | Direction | Use |
|---|---:|---|---|---|
| GPA0 | 21 | `RTD1_CS` | Out | MAX31865 `U2` chip select |
| GPA1 | 22 | `RTD2_CS` | Out | MAX31865 `U6` chip select |
| GPA2 | 23 | `RTD3_CS` | Out | MAX31865 `U7` chip select |
| GPA3 | 24 | `RTD4_CS` | Out | MAX31865 `U8` chip select |
| GPA4 | 25 | `FLASH_CS` | Out | W25Q128 `U5` chip select |
| GPA5 | 26 | `LTE_PWRKEY_G` | Out | 2N7002 `Q2` gate → A7672E PWRKEY |
| GPA6 | 27 | `LTE_RESET_G` | Out | 2N7002 `Q3` gate → A7672E RESET |
| GPA7 | 28 | `RTC_INT` | In | RV-3032-C7 interrupt |
| GPB0 | 1 | `LTE_STATUS_3V3` | In | A7672E STATUS through TXS0108E |
| GPB1 | 2 | `LTE_NETLIGHT_3V3` | In | A7672E NETLIGHT through TXS0108E |
| GPB2 | 3 | `PWRMUX_ST` | In | TPS2121 ST through 100 k/100 k divider |
| GPB3 | 4 | `PGOOD_5V` | In | LMR38020 PG through 100 k/150 k divider |
| GPB4 | 5 | `LTE_RI_3V3` | In | A7672E RI through TXS0108E |
| GPB5 | 6 | `LTE_PWR_EN` | Out | TPS62130A `U14` EN |
| GPB6 | 7 | `LTE_PG` | In | TPS62130A `U14` PG |
| GPB7 | 8 | — | — | Spare, no-connect |

> The MCP23017 drives slow signals only (chip selects, modem control, power enables). It is not
> used for SPI clock/data or UART timing.

---

## 4. UART allocation

The ESP32-C3 has two UART controllers. The service port uses the **USB Serial/JTAG** peripheral,
which frees both hardware UARTs:

| Endpoint | Peripheral | Pins | Notes |
|---|---|---|---|
| Service / flashing / console | USB Serial/JTAG | GPIO18/19 | No UART needed; `USB1` + `D1` |
| RS-485 | UART0 | GPIO20/21 | `RS485_RXD`/`RS485_TXD` to `U17` |
| LTE | UART1 | GPIO7/GPIO10 | `LTE_UART_TX_3V3`/`LTE_UART_RX_3V3` via `U15` |

The old 4-pin UART0 service header is **removed**; service is USB only. This is the only
allocation that gives both field buses a hardware UART. See
[decisions.md](decisions.md#adr-015--uart-allocation).

**Production note:** `RS485_DE` has a 100 kΩ pull-down, so the RS-485 driver is disabled at boot
and the UART0 ROM boot log cannot reach the bus. If a build must silence the ROM log entirely,
set `EFUSE_UART_PRINT_CONTROL=3`.

---

## 5. I²C addresses

| Device | Ref | Address | Strap |
|---|---|---|---|
| BME280 | `U10` | `0x76` | `SDO` low, `CSB` high |
| RV-3032-C7 | `U11` | `0x51` | Fixed |
| MCP23017 | `U16` | `0x20` | `A0`/`A1`/`A2` = GND |

---

## 6. Strapping-pin rules

| Pin | Default | Rule |
|---|---|---|
| GPIO2 | Pull-up (`R43` 10 kΩ) | Do not hold low at reset. It carries `MCP_INT`, which is high-Z until the expander is configured. |
| GPIO8 | Pull-up (`R40` 10 kΩ) | Do not hold low at reset; a high level enables the USB download path. |
| GPIO9 | Pull-up (`R39` 10 kΩ) + `SW3` to GND | Button to GND selects download mode; release for normal boot. |

No peripheral may fight these pull-ups during reset. The MCP23017 outputs default to inputs, so
they do not drive the bus at power-up.

---

## 7. Internal-flash pins

On the ESP32-C3FN4, package pins 19–24 are the embedded flash (`SPIHD`, `SPIWP`, `SPICS0`,
`SPICLK`, `SPID`, `SPIQ`). They are not general-purpose GPIOs and are left unconnected in the
schematic. Do not route them to headers, sensors or test points.

---

## 8. GPIO budget

| Function | Pins |
|---|---:|
| I²C | 2 |
| SPI | 3 |
| RS-485 UART | 2 |
| RS-485 DE | 1 |
| LTE UART | 2 |
| MCP23017 interrupt | 1 |
| USB | 2 |
| Crystal | 2 (dedicated) |
| **Total used** | **13 + 2 crystal** |

The four RTD chip-selects, the flash chip-select, the LTE PWRKEY/RESET and the LTE/status inputs
do **not** consume ESP32-C3 GPIOs: they are on the MCP23017. The remaining ESP32-C3 pins are the
internal-flash pins (unavailable), the strapping pins already listed, and the dedicated USB /
crystal / RF pins.
