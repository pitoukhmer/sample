#!/usr/bin/env python3
"""Builds the nine-tab master workbook named in the playbook (sections 6, 10, 12, 16, 17, 19) plus REPAIR, PERMISSIONS, RECEIVING, EXPERIMENTS."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
H={
"SKU":"SKU|Family|Brand|Exact_Model|Revision|Colour|Barcode|Supplier_ID|Platform|Skill_Level|Manufacturer_Age_Guidance|Included_Items|Required_Not_Included|Battery_Wh|Radio_Freq|Compatible_Parts_SKUs|Bin_Location|Landed_Cost|Net_Price|Displayed_Price|Warranty_Terms|Stock_State|Approval_Status|Evidence_Class|Notes",
"SUPPLIERS":"Supplier_ID|Brand|Chinese_Legal_Name|English_Name|USCC|Registry_Status|Registered_Address|Business_Scope|Factory_or_Trader|Brand_Authority_Document|Contact_Name|Role|Phone|Email|WeChat|Website|Marketplace_Store|Contract_Entity|Invoice_Entity|Bank_Beneficiary|Bank_Country|Currency|Incoterm|Port_or_Pickup|MOQ|Lead_Time|Payment_Terms|Warranty_Terms|Parts_Price_List|Battery_Documents|Radio_Documents|Inspection_Status|Sample_Score|Audit_Date|Approval_Status|Approver|Notes",
"RFQ":"RFQ_ID|Supplier_ID|Brand|Exact_Model|Revision|Role|Authority_Verified|MOQ|Unit_Price|Sample_Cost|Currency|Incoterm|Pickup_Port|Carton_Qty|Carton_cm|Gross_kg|Production_Days|Reorder_Days|Product_Total|Packaging|Inbound_Freight|Insurance|Duty_Tax_Nonrecoverable|Broker_Inspection|Expected_Saleable_Units|Landed_Cost_Per_Unit|Proposed_Net_Price|Payment_Fee|Delivery_Subsidy|Warranty_Reserve|Contribution|Contribution_Percent|Parts_Complete|Battery_Docs|Radio_Review|Lead_Time_Total|Score|Critical_Fail|Decision|Approver|Sent_Date|Reply_Date|Approval_Status",
"LANDED_COST":"See 03_FINANCE/CUBE_RC_ZERO_Finance_Model.xlsx sheet LANDED_COST (single source; do not duplicate numbers here)|SKU|Quote_Ref|Landed_Cost_Per_Unit|Date_Locked|Approved_By",
"ORDERS":"Order_ID|Created_At|Channel|Content_ID|Customer_ID|Language|Customer_Name|Phone|Address|Province_Country|Product_SKU|Revision_Color|Quantity|Compatible_Parts_SKU|Net_Sales|Discount|VAT|Delivery_Charged|Delivery_Cost|Payment_Method|Payment_Fee|Payment_Status|COD_Amount|Landed_Cost|Packaging_Cost|Warranty_Reserve|Contribution|Picker|QC_By|Predispatch_Video_Link|Tracking|Dispatched_At|Delivered_At|Delivery_Status|Return_Status|Warranty_Case_ID|Repeat_Customer|Notes",
"WARRANTY":"Case_ID|Opened_At|Order_ID|Customer_ID|SKU|Serial_Batch|Symptom|Evidence_Link|Category(arrival damage/defect/wear/crash/water/modification/battery)|Battery_Condition|Items_Received|Ack_At|Physical_Receipt_At|Diagnosis_At|Decision|Estimate|Customer_Approval_At|Parts_Used|Labor_Minutes|Cost|Charged|Technician|Test_Result|Returned_At|Supplier_Claim_ID|Status|Next_Update_Due",
"CONTENT":"Content_ID|Publish_Date|Pillar|Product_SKU|Platform|Language|Viewer_Problem|Hook_A|Hook_B|Format|Presenter_Creator|Permission_Link|Shot_List_Link|Script_Link|CTA|Store_Link|Owner|Status|Posted_URL|Reach_24h|Views_24h|Watch_Time|Completion|Saves|Shares|Qualified_Messages|Orders|Net_Revenue|Contribution|Repeat_Orders_30d|Views_7d|Orders_7d|Winning_Element|Next_Test",
"KPI":"Week_Start|Cash_Available|Reserve_Balance|Net_Sales|Contribution|Fixed_Costs|Operating_Result|Paid_Orders|Qualified_Messages|Conversion|AOV|RC_Orders|RC_Orders_With_Parts|Parts_Attach_Rate|Dispatchable_Orders|On_Time_Dispatched|On_Time_Dispatch_Rate|Records_Counted|Records_Correct|Stock_Accuracy|Delivered_Units|Return_Defect_Cases|Return_Defect_Rate|Repairs_Closed|Avg_Repair_Days|Eligible_First_Customers|Repeat_30d|Repeat_Rate|Videos_Published|Content_Attributed_Orders|Ad_Spend|Content_Contribution_After_Spend|Freeze_Flag|Notes",
"EXPORT_TESTS":"Test_ID|Country|Order_ID|SKU|Carrier|Incoterm(DAP/DDP)|Importer_Of_Record|Net_Sales|Landed_Cost|Intl_Shipping_Cost|Destination_Tax_Duty|Who_Paid_Destination_Charges|Payment_Method|Payment_Fee|Settlement_Received_Date|Dispatched_At|Delivered_At|Days_In_Transit|Customs_Issue|Return|Contribution|Customer_Surprise_Charge(Y/N)|Notes",
"REPAIR":"Repair_ID|Received_At|Customer_ID|Exact_Model|Serial_Batch|Bought_From_Us(Y/N)|Symptom|Items_Left|Battery_Condition|Intake_Photos|Estimate_Parts|Estimate_Labor|Estimate_Total|Customer_Approved_At|Parts_Used_SKUs|Technician|Test_Video|Returned_At|Charged|Contribution|Failed_Parts_Kept_Until",
"PERMISSIONS":"Permission_ID|Creator_Owner|Contact|Footage_Link|People_Shown|Guardian_Consent_if_Minor|Platforms_Allowed|Organic_or_Paid_Ads|Editing_Allowed|Languages_Captions_Allowed|Start_End_or_Revocation_Process|Usage_Credit|Payment_or_Barter_if_Any|Music_Rights_Confirmed|Store_Owner_Approval|Permission_Evidence_Link|Date",
"RECEIVING":"Receipt_ID|PO_ID|Supplier_ID|SKU|Model_Revision|Batch|Cartons_Expected|Cartons_Received|Units_Expected|Units_Received|Visible_Damage|Golden_Sample_Match|Documents_Match|Labels_Manuals_Match|Function_Sample_Size|Function_Pass|Function_Fail|Appearance_Pass_Fail|Battery_Inspection|Radio_Model_Check|Parts_Accessories_Count|Saleable_Units|Quarantine_Units|Shortage_Units|Photos_Video_Link|QC_By|Date|Supplier_Claim_ID|Release_By",
"EXPERIMENTS":"Test_ID|Date|Hypothesis|Audience|Product_SKU|Content_IDs|Single_Variable_Changed|Control|Variant|Spend_Cap|Start|End|Primary_Metric|Guardrail_Metric|Minimum_Evidence|Result|Decision(REPEAT/REVISE/STOP)|Owner|Next_Action",
}
wb=Workbook(); wb.remove(wb.active)
for name,h in H.items():
    ws=wb.create_sheet(name)
    for i,t in enumerate(h.split("|"),1):
        c=ws.cell(row=1,column=i,value=t); c.font=Font(bold=True); c.fill=PatternFill("solid",fgColor="DDE6F0")
        ws.column_dimensions[c.column_letter].width=max(12,min(34,len(t)+2))
    ws.freeze_panes="A2"
    cols=h.split("|")
    if "Approval_Status" in cols:
        dv=DataValidation(type="list",formula1='"UNVERIFIED,SAMPLE,HOLD,APPROVED,REJECTED"',allow_blank=True)
        ws.add_data_validation(dv); L=ws.cell(row=1,column=cols.index("Approval_Status")+1).column_letter; dv.add(f"{L}2:{L}500")
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"CUBE_RC_ZERO_Master_Workbook.xlsx"); wb.save(out); print("wrote",out,len(wb.sheetnames),"tabs")
