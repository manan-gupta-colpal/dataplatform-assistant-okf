---
type: Reference
title: "Data Dictionary - Enterprise Common Column Naming Standards"
description: "Knowledge extracted from Data Dictionary - Enterprise Common Column Naming Standards.xlsx."
tags: [reference]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-122ffc
    resource: "file://source-documents/Data Dictionary - Enterprise Common Column Naming Standards.xlsx"
    title: "Data Dictionary - Enterprise Common Column Naming Standards.xlsx"
---

This concept was extracted from the source Office document `Data Dictionary - Enterprise Common Column Naming Standards.xlsx` in `source-documents/`.[^src-122ffc]

# Content

## Sheet: Sheet1
| Domain | Sub Domain | Field Name | Business Name | Description | Data Type (Aligning to Snowflake) | Comments |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Master Data |  | material_id | Material Identifier | Unique identifier for each material/product/SKU | VARCHAR(50) | Primary key for material master |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Master Data |  | material_name | Material Name | Full name or description of the material | VARCHAR(255) | Descriptive name of product |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Master Data |  | material_type | Material Type | Classification of material (Raw Material/Finished Good) | VARCHAR(30) | Categorization of product type |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Master Data |  | vendor_id | Vendor Identifier | Unique identifier for suppliers | VARCHAR(50) | Linked to vendor master |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Master Data |  | product_category | Product Category | High-level product classification | VARCHAR(100) | Broad product grouping |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Inventory | current_stock_qty | Current Stock Quantity | Quantity of material currently in inventory | NUMBER(18,2) | Real-time inventory level |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Inventory | stock_valuation | Stock Valuation | Monetary value of current inventory | NUMBER(18,2) | Inventory financial value |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | gl_account_num | General Ledger Account Number | Accounting code for financial tracking | VARCHAR(50) | Accounting classification |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | cost_center_id | Cost Center Identifier | Organizational unit for cost allocation | VARCHAR(50) | Internal cost tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Logistics | warehouse_id | Warehouse Identifier | Unique code for storage location | VARCHAR(50) | Logistics tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Logistics | shipping_method | Shipping Method | Mode of product transportation | VARCHAR(100) | Delivery mechanism |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Procurement | purchase_order_num | Purchase Order Number | Unique identifier for procurement order | VARCHAR(50) | Vendor transaction tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Procurement | order_status | Order Status | Current status of purchase order | VARCHAR(30) | Order lifecycle tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| R&D | Quality | batch_num | Batch Number | Unique identifier for product batch | VARCHAR(50) | Quality and traceability |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| R&D | Quality | expiry_date | Expiry Date | Product expiration date | DATE | Shelf life tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Master Data | Customer | customer_id | Customer Identifier | Unique customer reference | VARCHAR(50) | Customer master key |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Master Data | Customer | customer_segment | Customer Segment | Customer classification | VARCHAR(100) | Marketing segmentation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Manufacturing | production_order_num | Production Order Number | Unique identifier for manufacturing order | VARCHAR(50) | Production tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Manufacturing | production_date | Production Date | Date of product manufacturing | DATE | Production timestamp |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sales_order_id | Sales Order Identifier | Unique sales order tracking number | VARCHAR(50) | Primary transaction key |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | order_date | Order Creation Date | Date when sales order was initiated | DATE | Transaction timestamp |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | order_type | Order Type | Classification of sales order | VARCHAR(30) | Sales channel categorization |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | customer_id | Customer Identifier | Unique customer reference number | VARCHAR(50) | Customer master key |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sold_to_party | Sold To Party | Primary customer for billing | VARCHAR(50) | Billing entity |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | ship_to_party | Ship To Party | Delivery destination customer | VARCHAR(50) | Shipping destination |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | bill_to_party | Bill To Party | Invoice recipient | VARCHAR(50) | Invoicing entity |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sales_org | Sales Organization | Organizational unit handling sale | VARCHAR(50) | Organizational structure |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | distribution_channel | Distribution Channel | Method of product distribution | VARCHAR(50) | Sales route |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | division | Division | Organizational business division | VARCHAR(50) | Business segment |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sales_district | Sales District | Geographical sales region | VARCHAR(100) | Regional sales classification |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sales_group | Sales Group | Sales team or group identifier | VARCHAR(50) | Sales team tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sales_office | Sales Office | Physical sales location | VARCHAR(100) | Operational location |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | order_status | Order Status | Current stage of sales order | VARCHAR(30) | Order lifecycle tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | priority_code | Order Priority | Urgency of sales order | VARCHAR(20) | Order processing priority |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | total_order_amount | Total Order Amount | Gross monetary value of order | NUMBER(18,2) | Financial transaction value |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | net_order_amount | Net Order Amount | Net monetary value after adjustments | NUMBER(18,2) | Financial settlement |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | currency_code | Currency Code | Transaction currency identifier | VARCHAR(10) | Financial reporting |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | payment_terms | Payment Terms | Agreed payment conditions | VARCHAR(100) | Financial agreement |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | incoterms | Incoterms | International commercial terms | VARCHAR(50) | Shipping agreement |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | pricing_date | Pricing Date | Date used for price determination | DATE | Pricing reference |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | requested_delivery_date | Requested Delivery Date | Customer desired delivery date | DATE | Delivery expectation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | actual_delivery_date | Actual Delivery Date | Date of actual product delivery | DATE | Delivery performance |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | rejected_flag | Order Rejection Flag | Indicates if order was rejected | VARCHAR(1) | Order validation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | blocked_flag | Order Block Flag | Indicates if order is blocked | VARCHAR(1) | Order restriction |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | reason_code | Rejection Reason Code | Specific reason for order issues | VARCHAR(50) | Order exception tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | sales_representative_id | Sales Representative ID | Unique identifier for sales person | VARCHAR(50) | Sales personnel tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | commission_amount | Commission Amount | Sales representative earnings | NUMBER(18,2) | Compensation calculation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | customer_po_number | Customer PO Number | Customer's purchase order reference | VARCHAR(50) | External reference tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | quote_reference_id | Quote Reference ID | Related sales quote identifier | VARCHAR(50) | Pre-order documentation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain | Customer Service | contract_reference_id | Contract Reference ID | Associated sales contract | VARCHAR(50) | Long-term agreement |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | material_id | Material Identifier | Unique product/material code | VARCHAR(50) | Product master key |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | material_description | Material Description | Detailed product description | VARCHAR(255) | Product specification |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | material_type | Material Type | Product classification | VARCHAR(50) | Product categorization |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | procurement_type | Procurement Type | Sourcing method for material | VARCHAR(30) | Purchasing strategy |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | plant_id | Plant Identifier | Manufacturing or storage location | VARCHAR(50) | Operational site |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | storage_location | Storage Location | Specific warehouse/storage area | VARCHAR(50) | Inventory management |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | stock_quantity | Stock Quantity | Current inventory level | NUMBER(18,3) | Inventory tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | unrestricted_stock | Unrestricted Stock | Freely available inventory | NUMBER(18,3) | Inventory availability |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | blocked_stock | Blocked Stock | Inventory under restriction | NUMBER(18,3) | Inventory control |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | quality_inspection_stock | Quality Inspection Stock | Stock under quality check | NUMBER(18,3) | Quality management |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | stock_value | Stock Value | Monetary value of inventory | NUMBER(18,3) | Financial inventory |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | valuation_class | Valuation Class | Accounting inventory classification | VARCHAR(50) | Financial reporting |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | mrp_controller | MRP Controller | Material requirements planning owner | VARCHAR(50) | Inventory planning |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | abc_indicator | ABC Indicator | Inventory classification | VARCHAR(10) | Inventory prioritization |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | reorder_point | Reorder Point | Inventory replenishment threshold | NUMBER(18,3) | Inventory management |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | maximum_stock_level | Maximum Stock Level | Upper inventory limit | NUMBER(18,3) | Inventory control |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | minimum_stock_level | Minimum Stock Level | Lower inventory threshold | NUMBER(18,3) | Inventory control |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | lead_time | Procurement Lead Time | Expected time for material procurement | NUMBER(10,2) | Supply planning |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | lot_size | Lot Size | Standard production/procurement batch | NUMBER(18,3) | Production planning |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | batch_management_flag | Batch Management Flag | Indicates batch tracking requirement | VARCHAR(1) | Quality tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | serial_number_flag | Serial Number Flag | Indicates serialized tracking | VARCHAR(1) | Traceability |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | shelf_life | Shelf Life | Product preservation duration | NUMBER(10,2) | Product lifecycle |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | temperature_condition | Storage Temperature Condition | Required storage temperature | VARCHAR(50) | Product preservation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | vendor_id | Vendor Identifier | Unique supplier code | VARCHAR(50) | Procurement tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | vendor_material_code | Vendor Material Code | Supplier's product reference | VARCHAR(50) | Supplier relationship |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | last_purchase_price | Last Purchase Price | Most recent procurement price | NUMBER(18,2) | Cost tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Supply Chain |  | standard_price | Standard Price | Established product price | NUMBER(18,2) | Cost management |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | gl_account | General Ledger Account | Accounting code for financial tracking | VARCHAR(50) | Accounting classification |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | cost_center_id | Cost Center Identifier | Organizational unit for cost allocation | VARCHAR(50) | Internal cost tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | profit_center_id | Profit Center Identifier | Organizational profit measurement unit | VARCHAR(50) | Profitability tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | business_area | Business Area | Organizational business segment | VARCHAR(50) | Financial segmentation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | segment | Financial Segment | Detailed financial classification | VARCHAR(100) | Reporting structure |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | fiscal_year | Fiscal Year | Financial reporting year | VARCHAR(10) | Accounting period |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | fiscal_period | Fiscal Period | Specific accounting period | VARCHAR(10) | Financial reporting |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | document_type | Document Type | Financial transaction classification | VARCHAR(30) | Accounting entry type |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | document_number | Document Number | Unique financial document identifier | VARCHAR(50) | Transaction tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | posting_date | Posting Date | Date of financial transaction | DATE | Accounting timestamp |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | document_date | Document Date | Date on financial document | DATE | Documentation reference |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | currency_key | Currency Key | Transaction currency identifier | VARCHAR(10) | Financial reporting |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | exchange_rate | Exchange Rate | Currency conversion rate | NUMBER(18,6) | Financial calculation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | reference_document | Reference Document | Related financial document | VARCHAR(50) | Transaction linkage |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | original_document | Original Document | Source financial document | VARCHAR(50) | Document traceability |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | amount_in_doc_currency | Amount in Document Currency | Transaction amount | NUMBER(18,2) | Financial value |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | amount_in_local_currency | Amount in Local Currency | Converted transaction amount | NUMBER(18,2) | Reporting currency |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | tax_amount | Tax Amount | Calculated tax value | NUMBER(18,2) | Tax calculation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | tax_code | Tax Code | Taxation classification | VARCHAR(50) | Tax reporting |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | payment_terms | Payment Terms | Financial settlement conditions | VARCHAR(100) | Payment agreement |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | payment_method | Payment Method | Transaction settlement method | VARCHAR(50) | Financial transaction |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | payment_block_status | Payment Block Status | Indicates payment restriction | VARCHAR(10) | Financial control |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | house_bank | House Bank | Company's primary banking institution | VARCHAR(50) | Banking relationship |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | bank_account | Bank Account Number | Specific bank account identifier | VARCHAR(50) | Financial transaction |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | clearing_date | Clearing Date | Date of financial settlement | DATE | Payment tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | due_date | Due Date | Payment deadline | DATE | Financial obligation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | discount_base_amount | Discount Base Amount | Amount eligible for discount | NUMBER(18,2) | Financial calculation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | discount_amount | Discount Amount | Calculated financial discount | NUMBER(18,2) | Cost reduction |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Finance |  | commitment_amount | Commitment Amount | Reserved financial allocation | NUMBER(18,2) | Budget tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

[^src-122ffc]: Data Dictionary - Enterprise Common Column Naming Standards.xlsx
