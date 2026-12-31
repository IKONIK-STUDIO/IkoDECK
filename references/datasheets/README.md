# IkoDECK datasheets

Use the [component specifications](../component-specifications/README.md) for the installed connections and the [BOM](../../BOM/BOM.csv) for ordering.

## Manufacturer PDFs

The source links work from GitHub. In the offline ZIP, open the matching filename under `references/datasheets/offline/`. Keep these third-party copies local unless you have permission to publish them. The included Git ignore rule excludes these PDFs from ordinary commits.

| Source PDF | Local filename | Pages | Use in IkoDECK |
|---|---|---:|---|
| [ESP32-WROOM-32 module, v3.8](https://documentation.espressif.com/esp32_wroom-32_datasheet_en.pdf) | `Espressif-ESP32-WROOM-32.pdf` | 46 | Module supply and pin functions. See the carrier listing below for USB and header layout. |
| [ESP32 series, v5.3](https://documentation.espressif.com/esp32_datasheet_en.pdf) | `Espressif-ESP32.pdf` | 78 | GPIO capabilities and electrical characteristics. |
| [ILI9488, V100 via LCDWiki](https://www.lcdwiki.com/res/MAR3953/ILI9488%20Data%20Sheet.pdf) | `Ilitek-ILI9488.pdf` | 343 | Controller commands and serial interface. Check breakout power separately. |
| [1N4148WS-G](https://www.vishay.com/docs/86460/1n4148ws-g.pdf) | `Vishay-1N4148WS-G.pdf` | 5 | SOD-323 outline and polarity for Matrix D1–D6. Select the G3-08 ordering code. |
| [SKRKAHE020, KRK-703](https://tech.alpsalpine.com/cms.media/product_spec_skrkahe020_en_e13b08c0c5.pdf) | `Alps-SKRKAHE020.pdf` | 6 | Exact part for Matrix SW1–SW24. Check operating force, travel and dimensions. |
| [SKRK series](https://tech.alpsalpine.com/cms.media/product_catalog_ta_02_skrk_en_150c125452.pdf) | `Alps-SKRK.pdf` | 2 | Family drawing and switch options. Use the exact specification above for this build. |
| [EC11E series](https://tech.alpsalpine.com/cms.media/product_catalog_ec_01_ec11e_en_611f078659.pdf) | `Alps-EC11E.pdf` | 2 | Main SW1 and SW2 footprint reference. The generic EC11 encoder in the BOM may differ. |

## Board components and supplier references

| BOM | Part and source | What to check |
|---|---|---|
| 2 | [Vishay 1N4148WS-G3-08 · PDF](https://www.vishay.com/docs/86460/1n4148ws-g.pdf) | SOD-323 outline, ordering code and cathode mark. The band goes to Matrix pad 1. |
| 3 | [Alps Alpine SKRKAHE020](https://tech.alpsalpine.com/e/products/detail/SKRKAHE020/) | Exact switch. See the dimensions, land pattern, travel, operating force and soldering instructions. |
| 4 | [Axial resistor selection](https://www.aliexpress.com/item/1005002489867848.html) | Supplier listing only. Select 10 kΩ, 1%, ¼ W. Check the body against the Main footprint. |
| 8 | [Alps Alpine EC11E family](https://tech.alpsalpine.com/e/products/category/encorders/sub/01/series/ec11e/) | KiCad footprint reference only. The [selected encoder](https://www.aliexpress.com/item/1005013773540342.html) is a generic EC11. Verify the shaft, common contact and push pair on the sample. |
| 16–17 | [Ninigi ZL262-SG series drawing · online only](https://www.tme.eu/Document/951e887d7e645db1a4e49e0834499c9b/zl262-sg.pdf) | ZL262-14SG and ZL262-6SG. Check the installed height including the mating header. |

## Development board and display

| BOM | Reference | Scope |
|---|---|---|
| 5 | [Do IT Smart · 30-pin ESP32 USB-C board](https://www.doitsmart.hu/shop/esp32-dev-kit-v1-30-pines-fejlesztopanel-wifi-es-bluetooth-kepesseggel-usb-c/) | Board selection. Confirm the USB end, pin labels and header spacing against Main J1 and J2. |
| 5 | [Espressif ESP32-WROOM-32 · PDF](https://documentation.espressif.com/esp32_wroom-32_datasheet_en.pdf) | Module operating conditions and pin functions. The USB interface and regulator belong to the carrier board. |
| 7 | [Ilitek ILI9488 datasheet via Crystalfontz](https://www.crystalfontz.com/controllers/Ilitek/ILI9488) | Controller commands, pixel formats and serial interface. Check the [3.5-inch non-touch breakout](https://www.aliexpress.com/item/1005009761383945.html) separately for VCC and backlight requirements. |

## Storage and external connections

- **6 and 15 · microSD.** The [SD Association simplified specifications](https://www.sdcard.org/downloads/pls/) include Part 1, Physical Layer, for SPI initialisation. See also [Espressif SD pull-up requirements](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/sd_pullup_requirements.html). The [six-pin reader](https://www.aliexpress.com/item/1005005302035188.html) is a 3.3 V breakout. Check its labels and fitted pull-ups before substituting a different module.
- **1 · Rear USB-C extension.** The [10 cm extension](https://www.aliexpress.com/item/1005012301793316.html) is a supplier selection. Check both USB data and power through the assembled cable before bonding the socket.

The supplier pages identify variants where a manufacturer part number was unavailable. For board-specific orientation and unused pins, use the [wiring guide](../../docs/assembly/wiring-guide.md).
