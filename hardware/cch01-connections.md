# CCH-01 pin-to-net connections

Generated from `hardware/cch01_design.py`. One row per symbol pin.

| Ref | Pin | Pin name | Net | DNP | Source |
|---|---|---|---|---|---|
| J1 | 1 | Pin_1 | VIN_24V |  | CCH-01 requirement: 24 V primary input |
| J1 | 2 | Pin_2 | GND |  | CCH-01 requirement: 24 V primary input |
| F1 | 1 | ~ | VIN_24V |  | Input protection: series fuse |
| F1 | 2 | ~ | VIN_FUSED |  | Input protection: series fuse |
| D3 | 1 | K | VIN_FUSED |  | TVS clamp < 80 V LMR38020 abs max; 33 V standoff |
| D3 | 2 | A | GND |  | TVS clamp < 80 V LMR38020 abs max; 33 V standoff |
| Q1 | 1 | G | VIN_GATE |  | DMP6023LE SOT-223: 1 G, 2/4 D, 3 S; reverse-polarity FET |
| Q1 | 2 | D | VIN_PROT |  | DMP6023LE SOT-223: 1 G, 2/4 D, 3 S; reverse-polarity FET |
| Q1 | 3 | S | VIN_FUSED |  | DMP6023LE SOT-223: 1 G, 2/4 D, 3 S; reverse-polarity FET |
| Q1 | 4 | D | VIN_PROT |  | DMP6023LE SOT-223: 1 G, 2/4 D, 3 S; reverse-polarity FET |
| R23 | 1 | ~ | VIN_GATE |  |  |
| R23 | 2 | ~ | GND |  |  |
| D4 | 1 | K | VIN_FUSED |  | 15 V gate-source clamp, DMP6023LE Vgs max +/-20 V |
| D4 | 2 | A | VIN_GATE |  | 15 V gate-source clamp, DMP6023LE Vgs max +/-20 V |
| C37 | 1 | ~ | VIN_PROT |  |  |
| C37 | 2 | ~ | GND |  |  |
| C38 | 1 | ~ | VIN_PROT |  |  |
| C38 | 2 | ~ | GND |  |  |
| C39 | 1 | ~ | VIN_PROT |  |  |
| C39 | 2 | ~ | GND |  |  |
| U1 | 1 | GND | GND |  | LMR38020 Table 6-1 |
| U1 | 2 | EN | BUCK_EN |  | LMR38020 Table 6-1 |
| U1 | 3 | VIN | VIN_PROT |  | LMR38020 Table 6-1 |
| U1 | 4 | RT/SYNC | BUCK_RT |  | LMR38020 Table 6-1 |
| U1 | 5 | FB | BUCK_FB |  | LMR38020 Table 6-1 |
| U1 | 6 | PG | PGOOD_5V |  | LMR38020 Table 6-1 |
| U1 | 7 | BOOT | BUCK_BOOT |  | LMR38020 Table 6-1 |
| U1 | 8 | SW | SW_5V |  | LMR38020 Table 6-1 |
| U1 | 9 | EP | GND |  | LMR38020 Table 6-1 |
| R24 | 1 | ~ | VIN_PROT |  |  |
| R24 | 2 | ~ | BUCK_EN |  |  |
| R25 | 1 | ~ | BUCK_EN |  |  |
| R25 | 2 | ~ | GND |  |  |
| R26 | 1 | ~ | BUCK_RT |  |  |
| R26 | 2 | ~ | GND |  |  |
| R27 | 1 | ~ | VOUT_5V |  |  |
| R27 | 2 | ~ | BUCK_FB |  |  |
| R28 | 1 | ~ | BUCK_FB |  |  |
| R28 | 2 | ~ | GND |  |  |
| C40 | 1 | ~ | BUCK_BOOT |  |  |
| C40 | 2 | ~ | SW_5V |  |  |
| L1 | 1 | ~ | SW_5V |  | LMR38020 Table 9-1: 22 uH for 5 V / 400 kHz |
| L1 | 2 | ~ | VOUT_5V |  | LMR38020 Table 9-1: 22 uH for 5 V / 400 kHz |
| C41 | 1 | ~ | VIN_PROT |  |  |
| C41 | 2 | ~ | GND |  |  |
| C42 | 1 | ~ | VIN_PROT |  |  |
| C42 | 2 | ~ | GND |  |  |
| C43 | 1 | ~ | VOUT_5V |  |  |
| C43 | 2 | ~ | GND |  |  |
| C44 | 1 | ~ | VOUT_5V |  |  |
| C44 | 2 | ~ | GND |  |  |
| C45 | 1 | ~ | VOUT_5V |  |  |
| C45 | 2 | ~ | GND |  |  |
| R29 | 1 | ~ | VOUT_5V |  |  |
| R29 | 2 | ~ | PGOOD_5V |  |  |
| R30 | 1 | ~ | PGOOD_5V |  |  |
| R30 | 2 | ~ | GND |  |  |
| U13 | 1 | OUT | VSYS |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 2 | IN2 | USB_VBUS |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 3 | CP2 | GND |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 4 | OV2 | GND |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 5 | OV1 | GND |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 6 | PR1 | VOUT_5V |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 7 | IN1 | VOUT_5V |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 8 | OUT | VSYS |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 9 | ST | PWRMUX_ST_RAW |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 10 | ILIM | MUX_ILIM |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 11 | SS | MUX_SS |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| U13 | 12 | GND | GND |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| R31 | 1 | ~ | PWRMUX_ST_RAW |  |  |
| R31 | 2 | ~ | PWRMUX_ST |  |  |
| R32 | 1 | ~ | PWRMUX_ST |  |  |
| R32 | 2 | ~ | GND |  |  |
| R33 | 1 | ~ | MUX_ILIM |  |  |
| R33 | 2 | ~ | GND |  |  |
| C46 | 1 | ~ | MUX_SS |  |  |
| C46 | 2 | ~ | GND |  |  |
| C47 | 1 | ~ | VOUT_5V |  |  |
| C47 | 2 | ~ | GND |  |  |
| C48 | 1 | ~ | VOUT_5V |  |  |
| C48 | 2 | ~ | GND |  |  |
| C49 | 1 | ~ | USB_VBUS |  |  |
| C49 | 2 | ~ | GND |  |  |
| C50 | 1 | ~ | USB_VBUS |  |  |
| C50 | 2 | ~ | GND |  |  |
| C51 | 1 | ~ | VSYS |  |  |
| C51 | 2 | ~ | GND |  |  |
| C52 | 1 | ~ | VSYS |  |  |
| C52 | 2 | ~ | GND |  |  |
| C53 | 1 | ~ | VSYS |  |  |
| C53 | 2 | ~ | GND |  |  |
| U4 | 1 | OUT | +3V3 |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 2 | NC | (no connect) |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 3 | SNS | +3V3 |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 4 | GND | GND |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 5 | EN | VSYS |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 6 | GND | GND |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 7 | NC | (no connect) |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 8 | IN | VSYS |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| U4 | 9 | EP | GND |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| C54 | 1 | ~ | VSYS |  |  |
| C54 | 2 | ~ | GND |  |  |
| C55 | 1 | ~ | VSYS |  |  |
| C55 | 2 | ~ | GND |  |  |
| C57 | 1 | ~ | +3V3 |  |  |
| C57 | 2 | ~ | GND |  |  |
| C58 | 1 | ~ | +3V3 |  |  |
| C58 | 2 | ~ | GND |  |  |
| C59 | 1 | ~ | +3V3 |  |  |
| C59 | 2 | ~ | GND |  |  |
| U14 | 1 | SW | SW_4V |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 2 | SW | SW_4V |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 3 | SW | SW_4V |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 4 | PG | LTE_PG |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 5 | FB | LTE_FB |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 6 | AGND | GND |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 7 | FSW | GND |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 8 | DEF | GND |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 9 | SS/TR | LTE_SS |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 10 | AVIN | VSYS |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 11 | PVIN | VSYS |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 12 | PVIN | VSYS |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 13 | EN | LTE_PWR_EN |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 14 | VOS | VOUT_4V |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 15 | PGND | GND |  | TPS62130A Pin Functions; FSW=DEF=GND |
| U14 | 16 | PGND | GND |  | TPS62130A Pin Functions; FSW=DEF=GND |
| R34 | 1 | ~ | VOUT_4V |  |  |
| R34 | 2 | ~ | LTE_FB |  |  |
| R35 | 1 | ~ | LTE_FB |  |  |
| R35 | 2 | ~ | GND |  |  |
| R36 | 1 | ~ | +3V3 |  |  |
| R36 | 2 | ~ | LTE_PG |  |  |
| R37 | 1 | ~ | LTE_PWR_EN |  |  |
| R37 | 2 | ~ | GND |  |  |
| C60 | 1 | ~ | VSYS |  |  |
| C60 | 2 | ~ | GND |  |  |
| C61 | 1 | ~ | VSYS |  |  |
| C61 | 2 | ~ | GND |  |  |
| C62 | 1 | ~ | LTE_SS |  |  |
| C62 | 2 | ~ | GND |  |  |
| L6 | 1 | ~ | SW_4V |  | TPS62130A recommended 2.2 uH |
| L6 | 2 | ~ | VOUT_4V |  | TPS62130A recommended 2.2 uH |
| C63 | 1 | ~ | VOUT_4V |  |  |
| C63 | 2 | ~ | GND |  |  |
| C64 | 1 | ~ | VOUT_4V |  |  |
| C64 | 2 | ~ | GND |  |  |
| C65 | 1 | ~ | VOUT_4V |  |  |
| C65 | 2 | ~ | GND |  |  |
| U3 | 1 | LNA_IN | ANT_2G4_MATCH |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 2 | VDD3P3 | +3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 3 | VDD3P3 | +3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 4 | GPIO0 | I2C_SDA |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 5 | GPIO1 | I2C_SCL |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 6 | GPIO2 | MCP_INT |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 7 | CHIP_EN | RESET_N |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 8 | GPIO3 | RS485_DE |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 9 | GPIO4 | SPI_SCK |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 10 | GPIO5 | SPI_MISO |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 11 | VDD3P3_RTC | +3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 12 | GPIO6 | SPI_MOSI |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 13 | GPIO7 | LTE_UART_TX_3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 14 | GPIO8 | GPIO8_STRAP |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 15 | GPIO9 | BOOT_N |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 16 | GPIO10 | LTE_UART_RX_3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 17 | VDD3P3_CPU | +3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 18 | VDD_SPI | VDD_SPI_DEC |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 19 | GPIO12 | (no connect) |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 20 | GPIO13 | (no connect) |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 21 | GPIO14 | (no connect) |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 22 | GPIO15 | (no connect) |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 23 | GPIO16 | (no connect) |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 24 | GPIO17 | (no connect) |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 25 | GPIO18 | USB_DM |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 26 | GPIO19 | USB_DP |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 27 | GPIO20 | RS485_RXD |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 28 | GPIO21 | RS485_TXD |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 29 | XTAL_N | XTAL_N |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 30 | XTAL_P | XTAL_P |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 31 | VDDA | VDDA_3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 32 | VDDA | VDDA_3V3 |  | ESP32-C3 Table 2-1; frozen pin map |
| U3 | 33 | GND | GND |  | ESP32-C3 Table 2-1; frozen pin map |
| L7 | 1 | ~ | +3V3 |  | ESP32-C3 VDDA supply filter |
| L7 | 2 | ~ | VDDA_3V3 |  | ESP32-C3 VDDA supply filter |
| C66 | 1 | ~ | +3V3 |  |  |
| C66 | 2 | ~ | GND |  |  |
| C67 | 1 | ~ | +3V3 |  |  |
| C67 | 2 | ~ | GND |  |  |
| C68 | 1 | ~ | +3V3 |  |  |
| C68 | 2 | ~ | GND |  |  |
| C69 | 1 | ~ | VDDA_3V3 |  |  |
| C69 | 2 | ~ | GND |  |  |
| C70 | 1 | ~ | VDDA_3V3 |  |  |
| C70 | 2 | ~ | GND |  |  |
| C71 | 1 | ~ | VDD_SPI_DEC |  |  |
| C71 | 2 | ~ | GND |  |  |
| X1 | 1 | XIN | XTAL_P |  | ESP32-C3 40 MHz crystal, 4-pad 3225, no series inductor |
| X1 | 2 | GND | GND |  | ESP32-C3 40 MHz crystal, 4-pad 3225, no series inductor |
| X1 | 3 | XOUT | XTAL_N |  | ESP32-C3 40 MHz crystal, 4-pad 3225, no series inductor |
| X1 | 4 | GND | GND |  | ESP32-C3 40 MHz crystal, 4-pad 3225, no series inductor |
| C72 | 1 | ~ | XTAL_P |  |  |
| C72 | 2 | ~ | GND |  |  |
| C73 | 1 | ~ | XTAL_N |  |  |
| C73 | 2 | ~ | GND |  |  |
| R38 | 1 | ~ | +3V3 |  |  |
| R38 | 2 | ~ | RESET_N |  |  |
| C74 | 1 | ~ | RESET_N |  |  |
| C74 | 2 | ~ | GND |  |  |
| SW2 | 1 | ~ | RESET_N |  | Reset button |
| SW2 | 2 | ~ | GND |  | Reset button |
| R39 | 1 | ~ | +3V3 |  |  |
| R39 | 2 | ~ | BOOT_N |  |  |
| SW3 | 1 | ~ | BOOT_N |  | BOOT button |
| SW3 | 2 | ~ | GND |  | BOOT button |
| R40 | 1 | ~ | +3V3 |  |  |
| R40 | 2 | ~ | GPIO8_STRAP |  |  |
| R41 | 1 | ~ | +3V3 |  |  |
| R41 | 2 | ~ | I2C_SDA |  |  |
| R42 | 1 | ~ | +3V3 |  |  |
| R42 | 2 | ~ | I2C_SCL |  |  |
| R43 | 1 | ~ | +3V3 |  |  |
| R43 | 2 | ~ | MCP_INT |  |  |
| R44 | 1 | ~ | +3V3 |  |  |
| R44 | 2 | ~ | RTC_INT |  |  |
| R45 | 1 | ~ | RS485_DE |  |  |
| R45 | 2 | ~ | GND |  |  |
| L3 | 1 | ~ | ANT_2G4_MATCH |  | Existing 2.4 GHz matching; tune in RF lab |
| L3 | 2 | ~ | ANT_2G4 |  | Existing 2.4 GHz matching; tune in RF lab |
| C75 | 1 | ~ | ANT_2G4_MATCH |  |  |
| C75 | 2 | ~ | GND |  |  |
| C76 | 1 | ~ | ANT_2G4 |  |  |
| C76 | 2 | ~ | GND |  |  |
| RF1 | 1 | RF | ANT_2G4 |  | Existing 2.4 GHz antenna connector |
| U5 | 1 | /CS | FLASH_CS |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 2 | DO/IO1 | SPI_MISO |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 3 | /WP/IO2 | +3V3 |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 4 | GND | GND |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 5 | DI/IO0 | SPI_MOSI |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 6 | CLK | SPI_SCK |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 7 | /HOLD/IO3 | +3V3 |  | W25Q128 pin description; /WP and /HOLD pulled high |
| U5 | 8 | VCC | +3V3 |  | W25Q128 pin description; /WP and /HOLD pulled high |
| C77 | 1 | ~ | +3V3 |  |  |
| C77 | 2 | ~ | GND |  |  |
| R46 | 1 | ~ | +3V3 |  |  |
| R46 | 2 | ~ | FLASH_CS |  |  |
| U2 | 1 | BIAS | RTD1_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 2 | REFIN+ | RTD1_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 3 | REFIN- | RTD1_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 4 | ISENSOR | RTD1_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 5 | FORCE+ | RTD1_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 6 | FORCE2 | RTD1_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 7 | RTDIN+ | RTD1_A2 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 8 | RTDIN- | RTD1_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 9 | FORCE- | RTD1_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 10 | GND2 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 11 | SDI | SPI_MOSI |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 12 | SCLK | SPI_SCK |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 13 | CS | RTD1_CS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 14 | SDO | SPI_MISO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 15 | DGND | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 16 | GND1 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 17 | N.C. | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 18 | DRDY | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 19 | DVDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 20 | VDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U2 | 21 | EP | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| R47 | 1 | ~ | RTD1_BIAS |  |  |
| R47 | 2 | ~ | RTD1_RREF_LO |  |  |
| C78 | 1 | ~ | +3V3 |  |  |
| C78 | 2 | ~ | GND |  |  |
| C79 | 1 | ~ | +3V3 |  |  |
| C79 | 2 | ~ | GND |  |  |
| C80 | 1 | ~ | RTD1_A2 |  |  |
| C80 | 2 | ~ | RTD1_B |  |  |
| R48 | 1 | ~ | +3V3 |  |  |
| R48 | 2 | ~ | RTD1_CS |  |  |
| CN5 | 1 | Pin_1 | RTD1_A1 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN5 | 2 | Pin_2 | RTD1_A2 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN5 | 3 | Pin_3 | RTD1_B |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| U6 | 1 | BIAS | RTD2_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 2 | REFIN+ | RTD2_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 3 | REFIN- | RTD2_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 4 | ISENSOR | RTD2_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 5 | FORCE+ | RTD2_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 6 | FORCE2 | RTD2_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 7 | RTDIN+ | RTD2_A2 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 8 | RTDIN- | RTD2_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 9 | FORCE- | RTD2_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 10 | GND2 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 11 | SDI | SPI_MOSI |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 12 | SCLK | SPI_SCK |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 13 | CS | RTD2_CS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 14 | SDO | SPI_MISO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 15 | DGND | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 16 | GND1 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 17 | N.C. | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 18 | DRDY | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 19 | DVDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 20 | VDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U6 | 21 | EP | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| R49 | 1 | ~ | RTD2_BIAS |  |  |
| R49 | 2 | ~ | RTD2_RREF_LO |  |  |
| C81 | 1 | ~ | +3V3 |  |  |
| C81 | 2 | ~ | GND |  |  |
| C82 | 1 | ~ | +3V3 |  |  |
| C82 | 2 | ~ | GND |  |  |
| C83 | 1 | ~ | RTD2_A2 |  |  |
| C83 | 2 | ~ | RTD2_B |  |  |
| R50 | 1 | ~ | +3V3 |  |  |
| R50 | 2 | ~ | RTD2_CS |  |  |
| CN6 | 1 | Pin_1 | RTD2_A1 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN6 | 2 | Pin_2 | RTD2_A2 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN6 | 3 | Pin_3 | RTD2_B |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| U7 | 1 | BIAS | RTD3_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 2 | REFIN+ | RTD3_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 3 | REFIN- | RTD3_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 4 | ISENSOR | RTD3_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 5 | FORCE+ | RTD3_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 6 | FORCE2 | RTD3_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 7 | RTDIN+ | RTD3_A2 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 8 | RTDIN- | RTD3_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 9 | FORCE- | RTD3_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 10 | GND2 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 11 | SDI | SPI_MOSI |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 12 | SCLK | SPI_SCK |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 13 | CS | RTD3_CS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 14 | SDO | SPI_MISO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 15 | DGND | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 16 | GND1 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 17 | N.C. | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 18 | DRDY | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 19 | DVDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 20 | VDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U7 | 21 | EP | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| R51 | 1 | ~ | RTD3_BIAS |  |  |
| R51 | 2 | ~ | RTD3_RREF_LO |  |  |
| C84 | 1 | ~ | +3V3 |  |  |
| C84 | 2 | ~ | GND |  |  |
| C85 | 1 | ~ | +3V3 |  |  |
| C85 | 2 | ~ | GND |  |  |
| C86 | 1 | ~ | RTD3_A2 |  |  |
| C86 | 2 | ~ | RTD3_B |  |  |
| R52 | 1 | ~ | +3V3 |  |  |
| R52 | 2 | ~ | RTD3_CS |  |  |
| CN7 | 1 | Pin_1 | RTD3_A1 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN7 | 2 | Pin_2 | RTD3_A2 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN7 | 3 | Pin_3 | RTD3_B |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| U8 | 1 | BIAS | RTD4_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 2 | REFIN+ | RTD4_BIAS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 3 | REFIN- | RTD4_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 4 | ISENSOR | RTD4_RREF_LO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 5 | FORCE+ | RTD4_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 6 | FORCE2 | RTD4_A1 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 7 | RTDIN+ | RTD4_A2 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 8 | RTDIN- | RTD4_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 9 | FORCE- | RTD4_B |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 10 | GND2 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 11 | SDI | SPI_MOSI |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 12 | SCLK | SPI_SCK |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 13 | CS | RTD4_CS |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 14 | SDO | SPI_MISO |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 15 | DGND | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 16 | GND1 | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 17 | N.C. | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 18 | DRDY | (no connect) |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 19 | DVDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 20 | VDD | +3V3 |  | MAX31865 Pin Description; 3-wire reference circuit |
| U8 | 21 | EP | GND |  | MAX31865 Pin Description; 3-wire reference circuit |
| R53 | 1 | ~ | RTD4_BIAS |  |  |
| R53 | 2 | ~ | RTD4_RREF_LO |  |  |
| C87 | 1 | ~ | +3V3 |  |  |
| C87 | 2 | ~ | GND |  |  |
| C88 | 1 | ~ | +3V3 |  |  |
| C88 | 2 | ~ | GND |  |  |
| C89 | 1 | ~ | RTD4_A2 |  |  |
| C89 | 2 | ~ | RTD4_B |  |  |
| R54 | 1 | ~ | +3V3 |  |  |
| R54 | 2 | ~ | RTD4_CS |  |  |
| CN8 | 1 | Pin_1 | RTD4_A1 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN8 | 2 | Pin_2 | RTD4_A2 |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| CN8 | 3 | Pin_3 | RTD4_B |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |
| U10 | 1 | GND | GND |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 2 | CSB | +3V3 |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 3 | SDI | I2C_SDA |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 4 | SCK | I2C_SCL |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 5 | SDO | GND |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 6 | VDDIO | +3V3 |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 7 | GND | GND |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| U10 | 8 | VDD | +3V3 |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| C90 | 1 | ~ | +3V3 |  |  |
| C90 | 2 | ~ | GND |  |  |
| C91 | 1 | ~ | +3V3 |  |  |
| C91 | 2 | ~ | GND |  |  |
| U11 | 1 | VBACKUP | VBAT_RTC |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 2 | SDA | I2C_SDA |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 3 | INT | RTC_INT |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 4 | EVI | GND |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 5 | VSS | GND |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 6 | VDD | +3V3 |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 7 | CLKOUT | (no connect) |  | RV-3032-C7 pin description; EVI tied low |
| U11 | 8 | SCL | I2C_SCL |  | RV-3032-C7 pin description; EVI tied low |
| BT1 | 1 | + | VBAT_RTC |  | ML621 rechargeable cell; TCM=3.0 V, TCR=2 kOhm in FW |
| BT1 | 2 | - | GND |  | ML621 rechargeable cell; TCM=3.0 V, TCR=2 kOhm in FW |
| C92 | 1 | ~ | +3V3 |  |  |
| C92 | 2 | ~ | GND |  |  |
| C93 | 1 | ~ | VBAT_RTC |  |  |
| C93 | 2 | ~ | GND |  |  |
| C56 | 1 | ~ | VBAT_RTC | DNP |  |
| C56 | 2 | ~ | GND | DNP |  |
| U16 | 1 | GPB0 | LTE_STATUS_3V3 |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 2 | GPB1 | LTE_NETLIGHT_3V3 |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 3 | GPB2 | PWRMUX_ST |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 4 | GPB3 | PGOOD_5V |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 5 | GPB4 | LTE_RI_3V3 |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 6 | GPB5 | LTE_PWR_EN |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 7 | GPB6 | LTE_PG |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 8 | GPB7 | (no connect) |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 9 | VDD | +3V3 |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 10 | VSS | GND |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 11 | NC | (no connect) |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 12 | SCL | I2C_SCL |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 13 | SDA | I2C_SDA |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 14 | NC | (no connect) |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 15 | A0 | GND |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 16 | A1 | GND |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 17 | A2 | GND |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 18 | /RESET | MCP_RST |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 19 | INTB | (no connect) |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 20 | INTA | MCP_INT |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 21 | GPA0 | RTD1_CS |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 22 | GPA1 | RTD2_CS |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 23 | GPA2 | RTD3_CS |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 24 | GPA3 | RTD4_CS |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 25 | GPA4 | FLASH_CS |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 26 | GPA5 | LTE_PWRKEY_G |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 27 | GPA6 | LTE_RESET_G |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 28 | GPA7 | RTC_INT |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| U16 | 29 | EP | GND |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| C94 | 1 | ~ | +3V3 |  |  |
| C94 | 2 | ~ | GND |  |  |
| R55 | 1 | ~ | +3V3 |  |  |
| R55 | 2 | ~ | MCP_RST |  |  |
| USB1 | A1 | GND | GND |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A4 | VBUS | USB_VBUS |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A5 | CC1 | USB_CC1 |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A6 | D+ | USB_DP |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A7 | D- | USB_DM |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A8 | SBU1 | (no connect) |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A9 | VBUS | USB_VBUS |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | A12 | GND | GND |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B1 | GND | GND |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B4 | VBUS | USB_VBUS |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B5 | CC2 | USB_CC2 |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B6 | D+ | USB_DP |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B7 | D- | USB_DM |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B8 | SBU2 | (no connect) |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B9 | VBUS | USB_VBUS |  | USB-C 16-pin receptacle, USB 2.0 device |
| USB1 | B12 | GND | GND |  | USB-C 16-pin receptacle, USB 2.0 device |
| D1 | 1 | I/O1 | USB_DP |  | USBLC6-2 flow-through ESD on USB data |
| D1 | 2 | GND | GND |  | USBLC6-2 flow-through ESD on USB data |
| D1 | 3 | I/O2 | USB_DM |  | USBLC6-2 flow-through ESD on USB data |
| D1 | 4 | I/O2 | USB_DM |  | USBLC6-2 flow-through ESD on USB data |
| D1 | 5 | VBUS | USB_VBUS |  | USBLC6-2 flow-through ESD on USB data |
| D1 | 6 | I/O1 | USB_DP |  | USBLC6-2 flow-through ESD on USB data |
| D2 | 1 | K | USB_VBUS |  | USB VBUS 5 V TVS |
| D2 | 2 | A | GND |  | USB VBUS 5 V TVS |
| R56 | 1 | ~ | USB_CC1 |  |  |
| R56 | 2 | ~ | GND |  |  |
| R57 | 1 | ~ | USB_CC2 |  |  |
| R57 | 2 | ~ | GND |  |  |
| C95 | 1 | ~ | USB_VBUS |  |  |
| C95 | 2 | ~ | GND |  |  |
| C96 | 1 | ~ | USB_VBUS |  |  |
| C96 | 2 | ~ | GND |  |  |
| L8 | 1 | ~ | VOUT_4V |  | A7672X HW design 3.1.1: ferrite on VBAT if noise present |
| L8 | 2 | ~ | LTE_VBAT |  | A7672X HW design 3.1.1: ferrite on VBAT if noise present |
| C97 | 1 | ~ | LTE_VBAT |  |  |
| C97 | 2 | ~ | GND |  |  |
| C98 | 1 | ~ | LTE_VBAT |  |  |
| C98 | 2 | ~ | GND |  |  |
| C99 | 1 | ~ | LTE_VBAT |  |  |
| C99 | 2 | ~ | GND |  |  |
| C100 | 1 | ~ | LTE_VBAT |  |  |
| C100 | 2 | ~ | GND |  |  |
| C101 | 1 | ~ | LTE_VBAT |  |  |
| C101 | 2 | ~ | GND |  |  |
| C102 | 1 | ~ | LTE_VBAT |  |  |
| C102 | 2 | ~ | GND |  |  |
| D8 | 1 | K | LTE_VBAT |  | A7672X HW design: VBAT TVS, clamp < 10 V |
| D8 | 2 | A | GND |  | A7672X HW design: VBAT TVS, clamp < 10 V |
| U12 | 1 | PWRKEY | LTE_PWRKEY |  | A7672X Hardware Design Table 3 |
| U12 | 2 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 3 | DTR | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 4 | RI | LTE_RI_1V8 |  | A7672X Hardware Design Table 3 |
| U12 | 5 | DCD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 6 | USB_BOOT | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 7 | CTS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 8 | RTS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 9 | TXD | LTE_UART_RX_1V8 |  | A7672X Hardware Design Table 3 |
| U12 | 10 | RXD | LTE_UART_TX_1V8 |  | A7672X Hardware Design Table 3 |
| U12 | 11 | SPI_CLK | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 12 | SPI_CS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 13 | SPI_MOSI | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 14 | SPI_MISO | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 15 | VDD_1V8 | LTE_VDD_1V8 |  | A7672X Hardware Design Table 3 |
| U12 | 16 | RESET | LTE_RESET |  | A7672X Hardware Design Table 3 |
| U12 | 17 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 18 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 19 | GPIO1 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 20 | MK_IN_3 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 21 | MK_OUT_3 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 22 | UART_LOG_RX | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 23 | UART_LOG_TX | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 24 | VBUS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 25 | ADC | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 26 | GPIO2 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 27 | USB_DP | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 28 | USB_DM | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 29 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 30 | USIM1_VDD | SIM_VDD |  | A7672X Hardware Design Table 3 |
| U12 | 31 | USIM1_DATA | SIM_DATA |  | A7672X Hardware Design Table 3 |
| U12 | 32 | USIM1_CLK | SIM_CLK |  | A7672X Hardware Design Table 3 |
| U12 | 33 | USIM1_RST | SIM_RST |  | A7672X Hardware Design Table 3 |
| U12 | 34 | USIM1_DET | SIM_DET |  | A7672X Hardware Design Table 3 |
| U12 | 35 | MK_OUT_6/I2C3_SDA | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 36 | MK_IN_6/I2C3_SCL | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 37 | I2C_SDA | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 38 | I2C_SCL | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 39 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 40 | EAR_P | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 41 | EAR_N | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 42 | MIC_P | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 43 | MIC_N | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 44 | MK_OUT_2 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 45 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 46 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 47 | MK_IN_2 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 48 | GPIO3 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 49 | UART3_RXD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 50 | UART3_TXD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 51 | VBAT_ADC | LTE_VBAT_ADC |  | A7672X Hardware Design Table 3 |
| U12 | 52 | NETLIGHT | LTE_NETLIGHT_1V8 |  | A7672X Hardware Design Table 3 |
| U12 | 53 | GPIO4 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 54 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 55 | VBAT | LTE_VBAT |  | A7672X Hardware Design Table 3 |
| U12 | 56 | VBAT | LTE_VBAT |  | A7672X Hardware Design Table 3 |
| U12 | 57 | VBAT | LTE_VBAT |  | A7672X Hardware Design Table 3 |
| U12 | 58 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 59 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 60 | RF_ANT | ANT_LTE_MOD |  | A7672X Hardware Design Table 3 |
| U12 | 61 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 62 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 63 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 64 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 65 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 66 | STATUS | LTE_STATUS_1V8 |  | A7672X Hardware Design Table 3 |
| U12 | 67 | MK_OUT_5 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 68 | MK_IN_5 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 69 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 70 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 71 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 72 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 73 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 74 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 75 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 76 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 77 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 78 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 79 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 80 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 81 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 82 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 83 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 84 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 85 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 86 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 87 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 88 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 89 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 90 | GNSS_ANT | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 91 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 92 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 93 | BT_ANT | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 94 | GND | GND |  | A7672X Hardware Design Table 3 |
| U12 | 95 | GNSS_TXD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 96 | GNSS_RXD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 97 | 1V8_GNSS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 98 | GNSS_PWRCTL | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 99 | VDD_2V8 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 100 | 1PPS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 101 | LCD_BL_PWM | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 102 | LCD_SPI_CLK | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 103 | LCD_SPI_TXD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 104 | LCD_SPI_RXD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 105 | LCD_SPI_CS | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 106 | LCD_RST | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 107 | LCD_DCX | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 108 | USIM2_DATA | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 109 | USIM2_CLK | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 110 | USIM2_VDD | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 111 | USIM2_RST | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 112 | USIM2_DET | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 113 | NC | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 114 | NC | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 115 | NC | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 116 | GNSS_VBKP | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 117 | CAM_I2C_SDA | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 118 | CAM_I2C_SCL | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 119 | CAM_PWDN | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 120 | CAM_RST | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 121 | CAM_MCLK | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 122 | CAM_SPI_D0 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 123 | CAM_SPI_D1 | (no connect) |  | A7672X Hardware Design Table 3 |
| U12 | 124 | CAM_SPI_CLK | (no connect) |  | A7672X Hardware Design Table 3 |
| R58 | 1 | ~ | LTE_VBAT |  |  |
| R58 | 2 | ~ | LTE_VBAT_ADC |  |  |
| R59 | 1 | ~ | LTE_VBAT_ADC |  |  |
| R59 | 2 | ~ | GND |  |  |
| Q2 | 1 | G | LTE_PWRKEY_G |  | A7672X PWRKEY: open-drain low 50 ms; internal pull-up to VBAT |
| Q2 | 2 | S | GND |  | A7672X PWRKEY: open-drain low 50 ms; internal pull-up to VBAT |
| Q2 | 3 | D | LTE_PWRKEY |  | A7672X PWRKEY: open-drain low 50 ms; internal pull-up to VBAT |
| Q3 | 1 | G | LTE_RESET_G |  | A7672X RESET: open-drain low 2.5 s; internal pull-up to VBAT |
| Q3 | 2 | S | GND |  | A7672X RESET: open-drain low 2.5 s; internal pull-up to VBAT |
| Q3 | 3 | D | LTE_RESET |  | A7672X RESET: open-drain low 2.5 s; internal pull-up to VBAT |
| R60 | 1 | ~ | LTE_PWRKEY_G |  |  |
| R60 | 2 | ~ | GND |  |  |
| R61 | 1 | ~ | LTE_RESET_G |  |  |
| R61 | 2 | ~ | GND |  |  |
| C103 | 1 | ~ | LTE_VDD_1V8 |  |  |
| C103 | 2 | ~ | GND |  |  |
| C104 | 1 | ~ | SIM_VDD |  |  |
| C104 | 2 | ~ | GND |  |  |
| U15 | 1 | VCCA | LTE_VDD_1V8 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 2 | A1 | LTE_UART_TX_1V8 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 3 | A2 | LTE_UART_RX_1V8 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 4 | A3 | LTE_STATUS_1V8 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 5 | A4 | LTE_NETLIGHT_1V8 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 6 | A5 | LTE_RI_1V8 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 7 | A6 | (no connect) |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 8 | A7 | (no connect) |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 9 | A8 | (no connect) |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 10 | GND | GND |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 11 | OE | TXS_OE |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 12 | B8 | (no connect) |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 13 | B7 | (no connect) |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 14 | B6 | (no connect) |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 15 | B5 | LTE_RI_3V3 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 16 | B4 | LTE_NETLIGHT_3V3 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 17 | B3 | LTE_STATUS_3V3 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 18 | B2 | LTE_UART_RX_3V3 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 19 | B1 | LTE_UART_TX_3V3 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| U15 | 20 | VCCB | +3V3 |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| R62 | 1 | ~ | LTE_VDD_1V8 |  |  |
| R62 | 2 | ~ | TXS_OE |  |  |
| C105 | 1 | ~ | LTE_VDD_1V8 |  |  |
| C105 | 2 | ~ | GND |  |  |
| C106 | 1 | ~ | +3V3 |  |  |
| C106 | 2 | ~ | GND |  |  |
| J3 | C1 | VDD | SIM_VDD |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | C2 | RST | SIM_RST |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | C3 | CLK | SIM_CLK |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | C5 | GND | GND |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | C6 | VPP | (no connect) |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | C7 | I/O | SIM_DATA |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | CSW | DET_SW | SIM_DET |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| J3 | DSW | DET_COM | GND |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| D5 | 1 | I/O1 | SIM_DATA |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| D5 | 2 | GND | GND |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| D5 | 3 | I/O2 | SIM_CLK |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| D5 | 4 | I/O2 | SIM_CLK |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| D5 | 5 | VBUS | SIM_VDD |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| D5 | 6 | I/O1 | SIM_DATA |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| D6 | 1 | I/O1 | SIM_RST |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |
| D6 | 2 | GND | GND |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |
| D6 | 3 | I/O2 | SIM_VDD |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |
| D6 | 4 | I/O2 | SIM_VDD |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |
| D6 | 5 | VBUS | SIM_VDD |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |
| D6 | 6 | I/O1 | SIM_RST |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |
| R63 | 1 | ~ | ANT_LTE_MOD |  |  |
| R63 | 2 | ~ | ANT_LTE |  |  |
| C107 | 1 | ~ | ANT_LTE_MOD | DNP |  |
| C107 | 2 | ~ | GND | DNP |  |
| C108 | 1 | ~ | ANT_LTE | DNP |  |
| C108 | 2 | ~ | GND | DNP |  |
| RF2 | 1 | RF | ANT_LTE |  | LTE antenna connector |
| U17 | 1 | GND1 | GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 2 | VDD | +3V3 |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 3 | GND1 | GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 4 | RXD | RS485_RXD |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 5 | /RE | RS485_DE |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 6 | DE | RS485_DE |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 7 | TXD | RS485_TXD |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 8 | VDD | +3V3 |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 9 | GND1 | GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 10 | GND1 | GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 11 | GND2 | ISO_GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 12 | VISOOUT | VISO_3V3 |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 13 | Y | RS485_A |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 14 | GND2 | ISO_GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 15 | Z | RS485_B |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 16 | GND2 | ISO_GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 17 | B | RS485_B |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 18 | A | RS485_A |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 19 | VISOIN | VISO_3V3 |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| U17 | 20 | GND2 | ISO_GND |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| C109 | 1 | ~ | +3V3 |  |  |
| C109 | 2 | ~ | GND |  |  |
| C110 | 1 | ~ | +3V3 |  |  |
| C110 | 2 | ~ | GND |  |  |
| C111 | 1 | ~ | VISO_3V3 |  |  |
| C111 | 2 | ~ | ISO_GND |  |  |
| C112 | 1 | ~ | VISO_3V3 |  |  |
| C112 | 2 | ~ | ISO_GND |  |  |
| R64 | 1 | ~ | RS485_A | DNP |  |
| R64 | 2 | ~ | TERM_NODE | DNP |  |
| J2 | 1 | Pin_1 | TERM_NODE |  | Termination jumper: fit to enable 120 ohm |
| J2 | 2 | Pin_2 | RS485_B |  | Termination jumper: fit to enable 120 ohm |
| R65 | 1 | ~ | VISO_3V3 |  |  |
| R65 | 2 | ~ | RS485_A |  |  |
| R66 | 1 | ~ | RS485_B |  |  |
| R66 | 2 | ~ | ISO_GND |  |  |
| D7 | 1 | I/O1 | RS485_A |  | SM712 RS-485 bus TVS |
| D7 | 2 | I/O2 | RS485_B |  | SM712 RS-485 bus TVS |
| D7 | 3 | GND | ISO_GND |  | SM712 RS-485 bus TVS |
| J4 | 1 | Pin_1 | RS485_A |  | RS-485 A / B / isolated ground |
| J4 | 2 | Pin_2 | RS485_B |  | RS-485 A / B / isolated ground |
| J4 | 3 | Pin_3 | ISO_GND |  | RS-485 A / B / isolated ground |
| TP1 | 1 | 1 | GND |  | Test point |
| TP2 | 1 | 1 | +3V3 |  | Test point |
| TP3 | 1 | 1 | VOUT_5V |  | Test point |
| TP4 | 1 | 1 | VOUT_4V |  | Test point |
| TP5 | 1 | 1 | I2C_SDA |  | Test point |
| TP6 | 1 | 1 | I2C_SCL |  | Test point |
| TP7 | 1 | 1 | RS485_A |  | Test point |
| TP8 | 1 | 1 | RS485_B |  | Test point |
| PF1 | 1 | pwr | GND |  | ERC power source flag |
| PF2 | 1 | pwr | ISO_GND |  | ERC power source flag |
| PF3 | 1 | pwr | VIN_PROT |  | ERC power source flag |
| PF4 | 1 | pwr | VOUT_5V |  | ERC power source flag |
| PF5 | 1 | pwr | USB_VBUS |  | ERC power source flag |
| PF6 | 1 | pwr | VOUT_4V |  | ERC power source flag |
| PF7 | 1 | pwr | LTE_VBAT |  | ERC power source flag |
| PF8 | 1 | pwr | VDDA_3V3 |  | ERC power source flag |
