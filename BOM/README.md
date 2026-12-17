
# Bill of Materials (BOM) Guide

## 1. Purpose

The Bill of Materials (BOM) lists all components required to build the IkoDECK.

The `BOM.csv` file contains component information, quantities, prices, suppliers, and additional notes.

This document explains how to interpret the CSV file, how costs are calculated, and how component alternatives are evaluated.

The goal is to make the project's component list transparent and allow others to estimate the cost of building their own IkoDECK.

## 2. BOM.csv Column Structure

The following table explains the purpose of each column in `BOM.csv`.

| Column | Description |
|---|---|
| `Component` | Name of the component. |
| `Quantity` | Number of units required to build one IkoDECK. |
| `Unit Price` | Purchase price of one individual unit, based on the available supplier or package price. |
| `Total Price` | Total cost of the required quantity of that component. |
| `Supplier` | Store or supplier from which the component can be purchased. |
| `Link` | Direct link to the product or its supplier page. |
| `Notes` | Additional information, such as existing components, package sizes, price dates, or alternative components. |

Column names should remain consistent throughout the BOM to ensure that the information is easy to understand and compare.

## 3. Cost Calculation and Exchange Rates

The total component cost is calculated using the quantities and unit prices listed in `BOM.csv`.

For each component:

`Total Price = Quantity × Unit Price`

The total BOM cost is the sum of all individual component costs.

### Shipping and Additional Costs

Product prices listed in the BOM represent component purchase prices. Shipping fees, customs duties, and other destination-dependent costs are not included in the component prices.

Shipping costs should be considered separately because they depend on the buyer's location, supplier, and order size.

If multiple components are purchased from the same supplier, shipping costs should not be counted separately for every component.

### Price Recording Dates

Component prices can change over time.

The date on which a price was checked must therefore be recorded in the `Notes` column.

Example:

`Price checked: 2026-12-17`

Prices should be updated when the listed product is no longer available or when a significant price change is identified.

### Currency Conversion

If a component is listed in a currency other than the BOM's main currency, its price must be converted using the exchange rate applicable on the recorded price-check date.

The original currency and price should be preserved in the `Notes` column when relevant.

## 4. Existing Components and Package Quantities

### Existing Components

Some components used in the IkoDECK may already be available to the project developers.

These components must still be included in the BOM so that another person can reproduce the complete build.

For components that were already owned, the `Notes` column should contain:

`Existing component`

The `Unit Price` must still represent the actual purchase price required to obtain that component.

This ensures that the BOM reflects the cost of building an IkoDECK from scratch rather than only the additional money spent by the original developers.

### Package Quantities

Some components may only be available in packages containing more units than the project requires.

For example, if the IkoDECK requires six components but the supplier only sells them in packages of ten:

- `Quantity` must be set to `6`, representing the number of components required by the IkoDECK.
- `Unit Price` must represent the price of one individual component, calculated from the package price.
- `Total Price` must represent the cost of the six components actually required.
- `Notes` must specify the package size and the fact that the supplier sells the component in a ten-piece package.

**Example:**

If a package of ten components costs €20:

| Column | Value |
|---|---|
| Quantity | 6 |
| Unit Price | €2.00 |
| Total Price | €12.00 |
| Notes | Sold in a package of 10. Package price: €20. |

The BOM calculates the cost of the six components used in the device, not the full package purchase price.

The remaining four components are not included in the IkoDECK's component cost.

## 5. Alternative Components and Compatibility

Alternative components may be listed when the original component becomes unavailable, is discontinued, or has a suitable replacement.

An alternative component must meet the technical requirements of the original component.

The following criteria should be considered when selecting alternatives:

- **Electrical compatibility:** Voltage, current, signal levels, and electrical characteristics must be compatible.
- **Physical compatibility:** Dimensions, mounting points, and connector types must fit the existing design.
- **Functional compatibility:** The alternative must provide the functionality required by the project.
- **Availability:** The component should be reasonably obtainable.
- **Cost:** The price should be considered when comparing suitable alternatives.

Electrical compatibility must be checked against the wiring documentation in [`docs/assembly/wiring-guide.md`](../docs/assembly/wiring-guide.md).

An alternative must not be considered compatible based only on its appearance or product name. Its technical specifications must be checked before use.

Alternative components should be documented in the `Notes` column or listed separately with their corresponding supplier links.

## 6. General Maintenance

The BOM must be kept up to date whenever a component is added, removed, replaced, or changed.

The following information should always be maintained:

- Correct component names and quantities.
- Current supplier information and product links.
- Price-check dates.
- Package-size information where applicable.
- Existing-component notes.
- Relevant alternative components.

The BOM should represent the actual hardware configuration of the IkoDECK and provide enough information for another person to estimate the cost and source the required components.