# ESP32-C3FN4 pin map and GPIO budget

**MCU:** Espressif ESP32-C3FN4, QFN-32 with exposed pad, 4 MB embedded flash.
**Package:** `QFN-32-EP(5x5)`, LCSC `C2848860`.
**Snapshot:** 5 December 2026 schematic backup. Verify against the live EasyEDA schematic.

> **Status:** this is a transcription of the current design, not a frozen allocation.
> “Free” means “not connected in the current snapshot”; it does not mean “safe to use without a
> review”. Strapping pins and the internal-flash pins have special constraints.

---

## 1. Pin table

| Pin | GPIO / function | Symbol pin | Net in schematic | Connection | Status |
|---:|---|---|---|---|---|
| 1 | — | `LNA_IN` | `LNA_IN` | 2.4 GHz matching (L3/C11/C12) → RF1 | Used |
| 2 | — | `VDD3P3` | VDD3P3 filter | L4 / C14 | Power — verify filter input |
| 3 | — | `VDD3P3` | VDD3P3 filter | L4 / C14 | Power — verify filter input |
| 4 | GPIO0 | `XTAL_32K_P` | — | Not connected | Free (32 kHz optional) |
| 5 | GPIO1 | `XTAL_32K_N` | — | Not connected | Free (32 kHz optional) |
| 6 | GPIO2 | `GPIO2` | — | R9 10 kΩ pull-up to 3.3 V | **Strapping** — free after boot |
| 7 | — | `CHIP_EN` | — | R10 10 kΩ pull-up, C23, SW2 reset | Reset |
| 8 | GPIO3 | `GPIO3` | — | Not connected | Free |
| 9 | GPIO4 | `MTMS` | — | Not connected | Free |
| 10 | GPIO5 | `MTDI` | — | Not connected | Free |
| 11 | — | `VDD3P3_RTC` | `+3.3V` | 3.3 V rail | Power |
| 12 | GPIO6 | `MTCK` | — | Not connected | Free |
| 13 | GPIO7 | `MTDO` | — | Not connected | Free |
| 14 | GPIO8 | `GPIO8` | — | R7 10 kΩ pull-up to 3.3 V | **Strapping** — free after boot |
| 15 | GPIO9 | `GPIO9` | — | R8 10 kΩ pull-up, SW3 BOOT to GND | **BOOT strapping** |
| 16 | GPIO10 | `GPIO10` | — | Not connected | Free |
| 17 | — | `VDD3P3_CPU` | `+3.3V` | 3.3 V rail | Power |
| 18 | — | `VDD_SPI` | `VDD_SPI` | C22 to GND | Internal flash supply — decouple only |
| 19 | — | `SPIHD` | — | Internal flash | **Not available** |
| 20 | — | `SPIWP` | — | Internal flash | **Not available** |
| 21 | — | `SPICS0` | — | Internal flash | **Not available** |
| 22 | — | `SPICLK` | — | Internal flash | **Not available** |
| 23 | — | `SPID` | — | Internal flash | **Not available** |
| 24 | — | `SPIQ` | — | Internal flash | **Not available** |
| 25 | GPIO18 | `GPIO18` | `ESP_D-` | USB-C D− via D1 | **USB — fixed** |
| 26 | GPIO19 | `GPIO19` | `ESP_D+` | USB-C D+ via D1 | **USB — fixed** |
| 27 | GPIO20 | `U0RXD` | `U-RX` | UART0 service header | **UART0 — service** |
| 28 | GPIO21 | `U0TXD` | `U-TX` | UART0 service header | **UART0 — service** |
| 29 | — | `XTAL_N` | `XTAL_N` | X1 / C8 / L2 | 40 MHz crystal |
| 30 | — | `XTAL_P` | `XTAL_P` | X1 / C9 | 40 MHz crystal |
| 31 | — | `VDDA` | `+3.3V` | 3.3 V rail | Power |
| 32 | — | `VDDA` | `+3.3V` | 3.3 V rail | Power |
| 33 | — | `EP` | — | Verify GND / thermal pad | **Verify** |

---

## 2. What is already committed

| Function | GPIO | Constraint |
|---|---|---|
| USB D− | GPIO18 | Native USB; do not reassign |
| USB D+ | GPIO19 | Native USB; do not reassign |
| UART0 RX | GPIO20 | Service header; shares UART0 |
| UART0 TX | GPIO21 | Service header; shares UART0 |
| BOOT | GPIO9 | Strapping; button to GND; pulled up |
| Strapping | GPIO2, GPIO8 | Pulled up; check reset state |
| Reset | CHIP_EN | R10 + C23 + SW2 |
| Internal flash | GPIO11–GPIO17 (package pins 19–24) | Not available as GPIO |
| 2.4 GHz | LNA_IN | RF matching → U.FL |

---

## 3. Free GPIOs in the current snapshot

| GPIO | Package pin | Notes |
|---|---:|---|
| GPIO0 | 4 | 32 kHz crystal pin; usable as GPIO if no 32 kHz crystal |
| GPIO1 | 5 | 32 kHz crystal pin; usable as GPIO if no 32 kHz crystal |
| GPIO2 | 6 | Strapping; external 10 kΩ pull-up; usable after boot |
| GPIO3 | 8 | Free |
| GPIO4 | 9 | Free |
| GPIO5 | 10 | Free |
| GPIO6 | 12 | Free |
| GPIO7 | 13 | Free |
| GPIO8 | 14 | Strapping; external 10 kΩ pull-up; usable after boot |
| GPIO9 | 15 | BOOT strapping; button; usable after boot with care |
| GPIO10 | 16 | Free |

**Count:** 11 pins, of which 3 are strapping pins and 2 are 32 kHz-capable pins. Treat the
practical “easy” budget as **6–8 pins** until the strapping and 32 kHz decisions are made.

---

## 4. GPIO budget for the full product

| Function | Pins | Notes |
|---|---:|---|
| External SPI (SCK, MOSI, MISO) | 3 | MAX31865 ×4 + W25Q128 |
| MAX31865 chip-selects | 4 | One per device, or decode |
| W25Q128 chip-select | 1 | If driven directly |
| I²C (SDA, SCL) | 2 | BME280 + RTC |
| LTE UART (TX, RX) | 2 | A7672E |
| LTE control (PWRKEY, RESET, STATUS) | 2–3 | At least PWRKEY; STATUS optional |
| RS-485 UART (TX, RX) | 2 | One UART controller |
| RS-485 DE | 1 | Unless an auto-direction transceiver is used |
| **Total (minimum)** | **14–17** | Before test points, LEDs, buzzer, etc. |

With 11 free pins (and only 6–8 easy pins), the full product **does not fit** on the ESP32-C3
GPIO budget. A expansion/decoding strategy is required.

### Recommended options

1. **Decode the four MAX31865 CS lines** with a 74HC138-type decoder (3 GPIO → 4 CS). This saves
   one pin and gives deterministic active-low selects. Add a pull-up on the decoder enable so all
   CS are inactive at reset.
2. **Use an I²C GPIO expander (MCP23017)** for slow signals: MAX31865 CS, flash CS, LTE
   PWRKEY/RESET/STATUS, RS-485 DE. Do **not** use it for SPI clock/data or UART.
3. **Free the UART0 service header** by using the ESP32-C3 USB Serial/JTAG for development, or
   add a UART mux. This is the only way to give both LTE and RS-485 a hardware UART.
4. **Drop or share** the W25Q128 if the internal 4 MB flash and a smaller buffer are sufficient.
   This saves one CS and one SPI device but reduces log retention.

---

## 5. UART allocation warning

The ESP32-C3 has **two UART controllers**:

- **UART0** — currently routed to GPIO20/21 and the service header.
- **UART1** — freely routable.

The product wants three serial endpoints: the service header, the LTE modem, and the RS-485
transceiver. Three endpoints cannot all have a dedicated hardware UART.

**Decision required before layout:**

| Option | Consequence |
|---|---|
| Service header on UART0, LTE on UART1, RS-485 on a software UART | Software UART is not recommended for a noisy industrial bus |
| Service header on UART0, RS-485 on UART1, LTE on a software UART | Same problem for LTE |
| USB Serial/JTAG for service; UART0 → LTE; UART1 → RS-485 | Best technical fit; service header becomes optional |
| UART mux/switch between service and one field bus | Adds a part and a mode pin; must not create two drivers |
| Shared RS-485/LTE bus | Not acceptable if both are active |

Record the chosen option in [decisions.md](decisions.md) and update this table.

---

## 6. Strapping-pin rules

| Pin | Default | Rule |
|---|---|---|
| GPIO2 | Pull-up | Do not hold low at reset unless the boot mode requires it |
| GPIO8 | Pull-up | Do not hold low at reset; check the ROM boot log |
| GPIO9 | Pull-up / BOOT | Button to GND selects download mode; release for normal boot |

Any new peripheral connected to these pins must not fight the pull-up or the button during
reset. If a pin is used as an output, verify the boot-time state of the external device.

---

## 7. Internal-flash pins

On the ESP32-C3FN4, the embedded flash uses the SPI pins on package pins 19–24
(`SPIHD`, `SPIWP`, `SPICS0`, `SPICLK`, `SPID`, `SPIQ`). These are **not** general-purpose GPIOs
on this package. Do not route them to headers, sensors or test points.

---

## 8. To fill in before layout freeze

| Function | GPIO | Peripheral | Notes |
|---|---|---|---|
| SPI_SCK | TBD | MAX31865 + W25Q128 | |
| SPI_MOSI | TBD | MAX31865 + W25Q128 | |
| SPI_MISO | TBD | MAX31865 + W25Q128 | |
| RTD1_CS | TBD | U2 | Unique net |
| RTD2_CS | TBD | U6 | Unique net |
| RTD3_CS | TBD | U7 | Unique net |
| RTD4_CS | TBD | U8 | Unique net |
| FLASH_CS | TBD | U5 | Direct or expander |
| I2C_SDA | TBD | BME280 + RTC | Pull-up to 3.3 V |
| I2C_SCL | TBD | BME280 + RTC | Pull-up to 3.3 V |
| LTE_TX | TBD | A7672E | UART allocation TBD |
| LTE_RX | TBD | A7672E | UART allocation TBD |
| LTE_PWRKEY | TBD | A7672E | |
| LTE_STATUS | TBD | A7672E | Optional |
| RS485_TX | TBD | Transceiver | UART allocation TBD |
| RS485_RX | TBD | Transceiver | UART allocation TBD |
| RS485_DE | TBD | Transceiver | Or auto-direction |
