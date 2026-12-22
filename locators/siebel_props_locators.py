"""
Auto-generated Siebel locators from FL_Props.qfl.
DO NOT EDIT MANUALLY — regenerate via HarmonyAI Migration Agent.
"""

SIEBEL_LOCATORS = {
    # button
    "Btn_GetArrivalDates": {
        'strategy':     "innertext",
        'value':        "GetArrivalDates, name:=GetArrivalDates",
        'raw':          "innertext:=GetArrivalDates, name:=GetArrivalDates",
        'element_type': "button",
    },
    # button
    "Btn_AvailableDates_OK": {
        'strategy':     "acc_name",
        'value':        "Available Dates List:OK, name:=OK",
        'raw':          "acc_name:=Available Dates List:OK, name:=OK",
        'element_type': "button",
    },
    # button
    "Btn_PaymentLines_Add": {
        'strategy':     "acc_name",
        'value':        "Payment Lines List:New, name:=New",
        'raw':          "acc_name:=Payment Lines List:New, name:=New",
        'element_type': "button",
    },
    # input
    "Edit_GiftCard": {
        'strategy':     "acc_name",
        'value':        "Gift Card #",
        'raw':          "acc_name:=Gift Card #",
        'element_type': "input",
    },
    # input
    "Edit_GiftCard_PIN": {
        'strategy':     "acc_name",
        'value':        "PIN #",
        'raw':          "acc_name:=PIN #",
        'element_type': "input",
    },
    # input
    "Edit_GiftCard_Amount": {
        'strategy':     "acc_name",
        'value':        "Payment Amount",
        'raw':          "acc_name:=Payment Amount",
        'element_type': "input",
    },
    # button
    "Btn_GiftCard_Balance": {
        'strategy':     "acc_name",
        'value':        "Payment Detail \u2013 Gift Card Form:Gift Card Balance, innertext:=Gift Card Balance",
        'raw':          "acc_name:=Payment Detail \u2013 Gift Card Form:Gift Card Balance, innertext:=Gift Card Balance",
        'element_type': "button",
    },
    # button
    "Btn_GiftCard_Authorize": {
        'strategy':     "acc_name",
        'value':        "Payment Detail \u2013 Gift Card Form:Authorize",
        'raw':          "acc_name:=Payment Detail \u2013 Gift Card Form:Authorize",
        'element_type': "button",
    },
    # link
    "lnk_FieldService": {
        'strategy':     "innertext",
        'value':        "Field Service, name:=Field Service",
        'raw':          "innertext:=Field Service, name:=Field Service",
        'element_type': "link",
    },
    # input
    "Edit_EnterSR": {
        'strategy':     "xpath",
        'value':        "//input[@rn='QuerySrchSpec']",
        'raw':          "xpath:=//input[@rn='QuerySrchSpec']",
        'element_type': "input",
    },
    # button
    "Btn_ClickGo": {
        'strategy':     "xpath",
        'value':        "//button[@rn='PopupQueryExecute']",
        'raw':          "xpath:=//button[@rn='PopupQueryExecute']",
        'element_type': "button",
    },
    # button
    "Btn_DPAgo": {
        'strategy':     "xpath",
        'value':        "(//button[@rn='ExecuteQuery'])[1]",
        'raw':          "xpath:=(//button[@rn='ExecuteQuery'])[1]",
        'element_type': "button",
    },
    # input
    "Edit_SRStatus": {
        'strategy':     "acc_name",
        'value':        "Status",
        'raw':          "acc_name:=Status",
        'element_type': "input",
    },
    # element
    "Chkbox_HDTxtOptin": {
        'strategy':     "acc_name",
        'value':        "HD Text Opt In",
        'raw':          "acc_name:=HD Text Opt In",
        'element_type': "element",
    },
    # link
    "lnk_HomeLink": {
        'strategy':     "html_id",
        'value':        "SC_HOME",
        'raw':          "html id:=SC_HOME",
        'element_type': "link",
    },
    # link
    "lnk_HomeLink_New": {
        'strategy':     "xpath",
        'value':        "//li[@id='SC_HOME'][1]",
        'raw':          "xpath:=//li[@id='SC_HOME'][1]",
        'element_type': "link",
    },
    # button
    "btn_BookNow": {
        'strategy':     "acc_name",
        'value':        "Service Request Form:Book Now",
        'raw':          "acc_name:=Service Request Form:Book Now",
        'element_type': "button",
    },
    # button
    "btn_Reserve": {
        'strategy':     "acc_name",
        'value':        "Available Schedules List:Reserve",
        'raw':          "acc_name:=Available Schedules List:Reserve",
        'element_type': "button",
    },
    # button
    "btn_ActivityPlus": {
        'strategy':     "acc_name",
        'value':        "Activities List:New",
        'raw':          "acc_name:=Activities List:New",
        'element_type': "button",
    },
    # list
    "list_ActivityType": {
        'strategy':     "html_id",
        'value':        "SC-manual-ActType",
        'raw':          "html id:=SC-manual-ActType",
        'element_type': "list",
    },
    # button
    "btn_PickSR": {
        'strategy':     "html_id",
        'value':        "SC-maualSr-button, name:=Pick Service Request",
        'raw':          "html id:=SC-maualSr-button, name:=Pick Service Request",
        'element_type': "button",
    },
    # list
    "list_SRType": {
        'strategy':     "html_id",
        'value':        "SR-Manual-Type, name:=manualSRType",
        'raw':          "html id:=SR-Manual-Type, name:=manualSRType",
        'element_type': "list",
    },
    # list
    "list_SRArea": {
        'strategy':     "html_id",
        'value':        "SR-Manual-Area, name:=manualSRArea",
        'raw':          "html id:=SR-Manual-Area, name:=manualSRArea",
        'element_type': "list",
    },
    # list
    "list_SRSubArea": {
        'strategy':     "html_id",
        'value':        "SR-Manual-SubArea, name:=manualSRSubArea",
        'raw':          "html id:=SR-Manual-SubArea, name:=manualSRSubArea",
        'element_type': "list",
    },
    # input
    "edit_LastNm": {
        'strategy':     "html_id",
        'value':        "cd-Last-Name, name:=SC_360_LastName",
        'raw':          "html id:=cd-Last-Name, name:=SC_360_LastName",
        'element_type': "input",
    },
    # element
    "element_NewSR": {
        'strategy':     "unknown",
        'value':        "outerhtml:=<label for=",
        'raw':          "outerhtml:=<label for=",
        'element_type': "element",
    },
    # element
    "element_Ordertoggle": {
        'strategy':     "xpath",
        'value':        "//span[text()=' if Predelivery - order related ']",
        'raw':          "xpath:=//span[text()=' if Predelivery - order related ']",
        'element_type': "element",
    },
    # element
    "element_Assettoggle": {
        'strategy':     "xpath",
        'value':        "//span[text()=' if Postdelivery - asset related ']",
        'raw':          "xpath:=//span[text()=' if Postdelivery - asset related ']",
        'element_type': "element",
    },
    # element
    "element_Noassettoggle": {
        'strategy':     "xpath",
        'value':        "//span[text()='No asset or order on contact file']",
        'raw':          "xpath:=//span[text()='No asset or order on contact file']",
        'element_type': "element",
    },
    # table
    "tblSRoders": {
        'strategy':     "xpath",
        'value':        "//table[@id='SC-Manual-existordertable']",
        'raw':          "xpath:=//table[@id='SC-Manual-existordertable']",
        'element_type': "table",
    },
    # input
    "edit_SRDesc": {
        'strategy':     "html_id",
        'value':        "SR-manual-DESC, name:=manualSRDesc",
        'raw':          "html id:=SR-manual-DESC, name:=manualSRDesc",
        'element_type': "input",
    },
    # button
    "btn_AddSelected": {
        'strategy':     "html_id",
        'value':        "SC-manual-saveSR, name:=Add Selected",
        'raw':          "html id:=SC-manual-saveSR, name:=Add Selected",
        'element_type': "button",
    },
    # button
    "btn_GotoContactAct": {
        'strategy':     "html_id",
        'value':        "Cancel-Manual-Activity-AC, name:=Go to Contact Activities",
        'raw':          "html id:=Cancel-Manual-Activity-AC, name:=Go to Contact Activities",
        'element_type': "button",
    },
    # element
    "element_Ordertog": {
        'strategy':     "xpath",
        'value':        "//DIV[@id='sc-manual-order-parent']/LABEL[1]",
        'raw':          "xpath:=//DIV[@id='sc-manual-order-parent']/LABEL[1]",
        'element_type': "element",
    },
    # table
    "tblSRLineItem": {
        'strategy':     "name",
        'value':        "existorderlineradio, column names:=Select;SKU #;Product;Line Total",
        'raw':          "name:=existorderlineradio, column names:=Select;SKU #;Product;Line Total",
        'element_type': "table",
    },
    # list
    "list_OriginatingProduct": {
        'strategy':     "html_id",
        'value':        "SR-Manual-Order-Prod",
        'raw':          "html id:=SR-Manual-Order-Prod",
        'element_type': "list",
    },
    # input
    "edit_OriginatingOrder": {
        'strategy':     "acc_name",
        'value':        "Originating Order #",
        'raw':          "acc_name:=Originating Order #",
        'element_type': "input",
    },
    # button
    "btn_OkOrder": {
        'strategy':     "acc_name",
        'value':        "Pick Order List:OK, name:=OK",
        'raw':          "acc_name:=Pick Order List:OK, name:=OK",
        'element_type': "button",
    },
    # input
    "edit_OriginatingOrderLineItem": {
        'strategy':     "acc_name",
        'value':        "Originating Order Line Items",
        'raw':          "acc_name:=Originating Order Line Items",
        'element_type': "input",
    },
    # button
    "btn_OrderChange": {
        'strategy':     "xpath",
        'value':        "(//span[@aria-label='Press F2 for Selection Field'])[5]",
        'raw':          "xpath:=(//span[@aria-label='Press F2 for Selection Field'])[5]",
        'element_type': "button",
    },
    # input
    "edit_OriginatingProduct": {
        'strategy':     "acc_name",
        'value':        "Originating Order Product",
        'raw':          "acc_name:=Originating Order Product",
        'element_type': "input",
    },
    # button
    "btn_OrderLines": {
        'strategy':     "name",
        'value':        "Order Lines",
        'raw':          "name:=Order Lines",
        'element_type': "button",
    },
    # button
    "btn_deleteRecord": {
        'strategy':     "unknown",
        'value':        "title:=Line Items List:Delete",
        'raw':          "title:=Line Items List:Delete",
        'element_type': "button",
    },
    # input
    "edit_FSFind": {
        'strategy':     "xpath",
        'value':        "//input[@title='Find']",
        'raw':          "xpath:=//input[@title='Find']",
        'element_type': "input",
    },
    # input
    "edit_FSValue": {
        'strategy':     "xpath",
        'value':        "//input[@title='Starting with']",
        'raw':          "xpath:=//input[@title='Starting with']",
        'element_type': "input",
    },
    # button
    "btn_FSGo": {
        'strategy':     "xpath",
        'value':        "//div[@class='siebui-btn-grp-search']//button[@title='Service Requests List:Go']",
        'raw':          "xpath:=//div[@class='siebui-btn-grp-search']//button[@title='Service Requests List:Go']",
        'element_type': "button",
    },
    # input
    "edit_DeliverySubType": {
        'strategy':     "acc_name",
        'value':        "Delivery Sub Type",
        'raw':          "acc_name:=Delivery Sub Type",
        'element_type': "input",
    },
    # input
    "edit_HDSRStatus": {
        'strategy':     "acc_name",
        'value':        "Status",
        'raw':          "acc_name:=Status",
        'element_type': "input",
    },
    # button
    "btn_Backshipping": {
        'strategy':     "html_id",
        'value':        "backtoship",
        'raw':          "html id:=backtoship",
        'element_type': "button",
    },
    # element
    "element_DeliveryTier": {
        'strategy':     "xpath",
        'value':        "(//div[text()='Home Delivery'])[1]",
        'raw':          "xpath:=(//div[text()='Home Delivery'])[1]",
        'element_type': "element",
    },
    # table
    "tblFStable": {
        'strategy':     "html_id",
        'value':        "hdsr-360-table",
        'raw':          "html id:=hdsr-360-table",
        'element_type': "table",
    },
    # element
    "element_gotocontact": {
        'strategy':     "html_id",
        'value':        "sc-360-goto-contact",
        'raw':          "html id:=sc-360-goto-contact",
        'element_type': "element",
    },
    # element
    "ContactPageProfImage": {
        'strategy':     "xpath",
        'value':        "//DIV[@id='SC-profile']/DIV[1]/IMG[1]",
        'raw':          "xpath:=//DIV[@id='SC-profile']/DIV[1]/IMG[1]",
        'element_type': "element",
    },
    # element
    "btnContactPageLogout": {
        'strategy':     "xpath",
        'value':        "//button[text()='Logout']",
        'raw':          "xpath:=//button[text()='Logout']",
        'element_type': "element",
    },
    # table
    "tblSRtable": {
        'strategy':     "html_id",
        'value':        "sr-360-table",
        'raw':          "html id:=sr-360-table",
        'element_type': "table",
    },
    # element
    "Img_FSpin": {
        'strategy':     "html_id",
        'value':        "HDSR-Pin",
        'raw':          "html id:=HDSR-Pin",
        'element_type': "element",
    },
    # element
    "Lnknotes": {
        'strategy':     "name",
        'value':        "Notes",
        'raw':          "name:=Notes",
        'element_type': "element",
    },
    # element
    "Lnkactivities": {
        'strategy':     "name",
        'value':        "Activities",
        'raw':          "name:=Activities",
        'element_type': "element",
    },
    # input
    "edit_Priority": {
        'strategy':     "acc_name",
        'value':        "Priority",
        'raw':          "acc_name:=Priority",
        'element_type': "input",
    },
    # input
    "edit_ScheduledStartDate": {
        'strategy':     "acc_name",
        'value':        "Scheduled Start Date",
        'raw':          "acc_name:=Scheduled Start Date",
        'element_type': "input",
    },
    # input
    "edit_ScheduledEndDate": {
        'strategy':     "acc_name",
        'value':        "Scheduled End Date",
        'raw':          "acc_name:=Scheduled End Date",
        'element_type': "input",
    },
    # input
    "edit_UpdatedStatus": {
        'strategy':     "acc_name",
        'value':        "Status",
        'raw':          "acc_name:=Status",
        'element_type': "input",
    },
    # button
    "btn_MoreScheduling": {
        'strategy':     "acc_name",
        'value':        "Available Schedules List:More",
        'raw':          "acc_name:=Available Schedules List:More",
        'element_type': "button",
    },
    # button
    "btn_CreateOpenTask": {
        'strategy':     "acc_name",
        'value':        "Service Request Form:Create Open Task",
        'raw':          "acc_name:=Service Request Form:Create Open Task",
        'element_type': "button",
    },
    # input
    "edit_TaskDate": {
        'strategy':     "acc_name",
        'value':        "Create Task Date",
        'raw':          "acc_name:=Create Task Date",
        'element_type': "input",
    },
    # button
    "btn_PickDateOk": {
        'strategy':     "acc_name",
        'value':        "Pick Date Form:OK",
        'raw':          "acc_name:=Pick Date Form:OK",
        'element_type': "button",
    },
    # input
    "edit_TaskDescription": {
        'strategy':     "acc_name",
        'value':        "Description, html tag:=TEXTAREA",
        'raw':          "acc_name:=Description, html tag:=TEXTAREA",
        'element_type': "input",
    },
    # element
    "LnkSalesOrder": {
        'strategy':     "xpath",
        'value':        "(//a[@rn='Sitemap.Sales Order Screen'])[1]",
        'raw':          "xpath:=(//a[@rn='Sitemap.Sales Order Screen'])[1]",
        'element_type': "element",
    },
    # element
    "LnkList": {
        'strategy':     "xpath",
        'value':        "(//a[@rn='Sitemap.Order Entry - My Orders View (Sales)'])[1]",
        'raw':          "xpath:=(//a[@rn='Sitemap.Order Entry - My Orders View (Sales)'])[1]",
        'element_type': "element",
    },
    # input
    "edit_AuthCode": {
        'strategy':     "acc_name",
        'value':        "Auth Code",
        'raw':          "acc_name:=Auth Code",
        'element_type': "input",
    },
    # input
    "edit_AuthStatus": {
        'strategy':     "acc_name",
        'value':        "Status",
        'raw':          "acc_name:=Status",
        'element_type': "input",
    },
    # button
    "btn_VerbalPaySubmit": {
        'strategy':     "acc_name",
        'value':        "Sales Order Form:Submit, name:=Submit",
        'raw':          "acc_name:=Sales Order Form:Submit, name:=Submit",
        'element_type': "button",
    },
    # element
    "ListOrders": {
        'strategy':     "innertext",
        'value':        " My Team's Sales Orders My Sales Orders All Sales Orders, name:=s_vis_div",
        'raw':          "innertext:= My Team's Sales Orders My Sales Orders All Sales Orders, name:=s_vis_div",
        'element_type': "element",
    },
    # element
    "Link_AssetContactPage": {
        'strategy':     "xpath",
        'value':        "//p[@id='Assets']/a",
        'raw':          "xpath:=//p[@id='Assets']/a",
        'element_type': "element",
    },
    # element
    "Link_AddAssets": {
        'strategy':     "xpath",
        'value':        "//img[@id='sc-c-create-asset-btn']",
        'raw':          "xpath:=//img[@id='sc-c-create-asset-btn']",
        'element_type': "element",
    },
    # input
    "Edit_SelectWholesaleOrd": {
        'strategy':     "xpath",
        'value':        "//Select[@id='Asset-IsWholeSalesOrder']",
        'raw':          "xpath:=//Select[@id='Asset-IsWholeSalesOrder']",
        'element_type': "input",
    },
    # input
    "Edit_Installeddate": {
        'strategy':     "xpath",
        'value':        "//input[@id='Asset-InstaledDate']",
        'raw':          "xpath:=//input[@id='Asset-InstaledDate']",
        'element_type': "input",
    },
    # input
    "Edit_WarrantyName": {
        'strategy':     "xpath",
        'value':        " //input[@id='Asset-WarentyName']",
        'raw':          "xpath:= //input[@id='Asset-WarentyName']",
        'element_type': "input",
    },
    # input
    "Edit_SKUName": {
        'strategy':     "xpath",
        'value':        " //input[@id='Asset-SKU']",
        'raw':          "xpath:= //input[@id='Asset-SKU']",
        'element_type': "input",
    },
    # input
    "Edit_AssetQunty": {
        'strategy':     "xpath",
        'value':        " //Select[@id='Asset-Quantity'] ",
        'raw':          "xpath:= //Select[@id='Asset-Quantity'] ",
        'element_type': "input",
    },
    # element
    "Button_SubmitNewAsset": {
        'strategy':     "xpath",
        'value':        " //button[@id='Create-Asset'] ",
        'raw':          "xpath:= //button[@id='Create-Asset'] ",
        'element_type': "element",
    },
    # element
    "Button_ActivitiesTabServiceOrd": {
        'strategy':     "unknown",
        'value':        "all items := Activities\t",
        'raw':          "all items := Activities\t",
        'element_type': "element",
    },
    # element
    "Table_ActivityServiceReq": {
        'strategy':     "xpath",
        'value':        "//table[@class='SC-table SC-table-manualAc']",
        'raw':          "xpath:=//table[@class='SC-table SC-table-manualAc']",
        'element_type': "element",
    },
    # element
    "Button_AssetSelect": {
        'strategy':     "unknown",
        'value':        "html id :=sc-select-exSR , innertext:= Add Selected",
        'raw':          "html id :=sc-select-exSR , innertext:= Add Selected",
        'element_type': "element",
    },
    # element
    "List_Disposition": {
        'strategy':     "html_id",
        'value':        "SC_Act_IntDis, all items:=;Task completed;Task canceled",
        'raw':          "html id:=SC_Act_IntDis, all items:=;Task completed;Task canceled",
        'element_type': "element",
    },
    # element
    "List_StatusActivty": {
        'strategy':     "unknown",
        'value':        "html id := SC_Act_Stat, name:=Status",
        'raw':          "html id := SC_Act_Stat, name:=Status",
        'element_type': "element",
    },
    # element
    "Button_ShowMore": {
        'strategy':     "acc_name",
        'value':        " Products and Services List:Show more",
        'raw':          "acc_name:= Products and Services List:Show more",
        'element_type': "element",
    },
    # element
    "Button_ShowLess": {
        'strategy':     "acc_name",
        'value':        " Products and Services List:Show less",
        'raw':          "acc_name:= Products and Services List:Show less",
        'element_type': "element",
    },
    # element
    "element_AssetTog": {
        'strategy':     "xpath",
        'value':        "//DIV[@id='sc-manual-asset-parent']/LABEL[1]",
        'raw':          "xpath:=//DIV[@id='sc-manual-asset-parent']/LABEL[1]",
        'element_type': "element",
    },
    # input
    "Edit_TrailendData": {
        'strategy':     "xpath",
        'value':        "//input[@name ='ScTrialExtdate']",
        'raw':          "xpath:=//input[@name ='ScTrialExtdate']",
        'element_type': "input",
    },
    # element
    "webEdit_CustCategory": {
        'strategy':     "html_id",
        'value':        "cd-Customer-Category",
        'raw':          "html id:=cd-Customer-Category",
        'element_type': "element",
    },
    # link
    "lnk_Shipment": {
        'strategy':     "xpath",
        'value':        "//a[text()='Shipment Tracking']",
        'raw':          "xpath:=//a[text()='Shipment Tracking']",
        'element_type': "link",
    },
    # button
    "btn_ServiceRegion_Query": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Regions List:Query']",
        'raw':          "xpath:=//button[@title='Service Regions List:Query']",
        'element_type': "button",
    },
    # button
    "btn_ExecuteQuery": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Regions List:Go' and @rn='ExecuteQuery']",
        'raw':          "xpath:=//button[@title='Service Regions List:Go' and @rn='ExecuteQuery']",
        'element_type': "button",
    },
    # link
    "lnk_Contacts": {
        'strategy':     "html_id",
        'value':        "SC_CONTACTS",
        'raw':          "html id:=SC_CONTACTS",
        'element_type': "link",
    },
    # input
    "Edit_CustomerNumber": {
        'strategy':     "xpath",
        'value':        "//input[@id='ifield2']",
        'raw':          "xpath:=//input[@id='ifield2']",
        'element_type': "input",
    },
    # button
    "btn_CustomerSearch": {
        'strategy':     "html_id",
        'value':        "sc-search",
        'raw':          "html id:=sc-search",
        'element_type': "button",
    },
    # button
    "btn_Customer360": {
        'strategy':     "html_id",
        'value':        "sc-snkpk-customer360",
        'raw':          "html id:=sc-snkpk-customer360",
        'element_type': "button",
    },
    # input
    "edit_FirstName": {
        'strategy':     "name",
        'value':        "SC_360_FirstName, html id:=cd-First-Name",
        'raw':          "name:=SC_360_FirstName, html id:=cd-First-Name",
        'element_type': "input",
    },
    # link
    "link_NewContact": {
        'strategy':     "xpath",
        'value':        "//span[text()='New Contact']",
        'raw':          "xpath:=//span[text()='New Contact']",
        'element_type': "link",
    },
    # link
    "lnk_Referal": {
        'strategy':     "xpath",
        'value':        "//a[text()='Referrals & Rewards']",
        'raw':          "xpath:=//a[text()='Referrals & Rewards']",
        'element_type': "link",
    },
    # input
    "Edit_lstName": {
        'strategy':     "xpath",
        'value':        "//input[@id='cd-Last-Name']",
        'raw':          "xpath:=//input[@id='cd-Last-Name']",
        'element_type': "input",
    },
    # input
    "Edit_ConFirstName": {
        'strategy':     "html_id",
        'value':        "cd-First-Name",
        'raw':          "html id:=cd-First-Name",
        'element_type': "input",
    },
    # table
    "tblrefer": {
        'strategy':     "xpath",
        'value':        "//table[@Summary='Member Contact List Applet']",
        'raw':          "xpath:=//table[@Summary='Member Contact List Applet']",
        'element_type': "table",
    },
    # element
    "table_ReferalRewards": {
        'strategy':     "xpath",
        'value':        "//div[@rn='Member Number']//ancestor::div[@class='ui-state-default ui-jqgrid-hdiv']//table",
        'raw':          "xpath:=//div[@rn='Member Number']//ancestor::div[@class='ui-state-default ui-jqgrid-hdiv']//table",
        'element_type': "element",
    },
    # button
    "btn_NewContactCreate": {
        'strategy':     "html_id",
        'value':        "SC-add-contact-btn",
        'raw':          "html id:=SC-add-contact-btn",
        'element_type': "button",
    },
    # element
    "lbl_selectReferredBy": {
        'strategy':     "xpath",
        'value':        "//label[@id='RefferedbyLabel']",
        'raw':          "xpath:=//label[@id='RefferedbyLabel']",
        'element_type': "element",
    },
    # button
    "btn_NewContactSearch": {
        'strategy':     "xpath",
        'value':        "//button[@class='SC-SO-search-button']",
        'raw':          "xpath:=//button[@class='SC-SO-search-button']",
        'element_type': "button",
    },
    # element
    "sel_selectFirstContact": {
        'strategy':     "html_id",
        'value':        "SC-table-referral-search-contact",
        'raw':          "html id:=SC-table-referral-search-contact",
        'element_type': "element",
    },
    # table
    "tbl_AssetTable": {
        'strategy':     "xpath",
        'value':        "//table[@summary='Account Details']",
        'raw':          "xpath:=//table[@summary='Account Details']",
        'element_type': "table",
    },
    # table
    "tbl_ParentAsset": {
        'strategy':     "xpath",
        'value':        "//table[@aria-labelledby='gbox_s_2_l']",
        'raw':          "xpath:=//table[@aria-labelledby='gbox_s_2_l']",
        'element_type': "table",
    },
    # element
    "WebElement_ReferedSleepNumber": {
        'strategy':     "xpath",
        'value':        "//span[contains(text(), 'customer referred to Sleep Number')]",
        'raw':          "xpath:=//span[contains(text(), 'customer referred to Sleep Number')]",
        'element_type': "element",
    },
    # button
    "WebButton_ReferedYes": {
        'strategy':     "unknown",
        'value':        "html id :=referral-yes-button",
        'raw':          "html id :=referral-yes-button",
        'element_type': "button",
    },
    # button
    "WebButton_ReferedNo": {
        'strategy':     "unknown",
        'value':        "html id :=referral-no-button",
        'raw':          "html id :=referral-no-button",
        'element_type': "button",
    },
    # element
    "Link_ContactsSalesorderPG": {
        'strategy':     "xpath",
        'value':        "(//li[@id='SC_CONTACTS'])[1]",
        'raw':          "xpath:=(//li[@id='SC_CONTACTS'])[1]",
        'element_type': "element",
    },
    # element
    "Link_HomeSalesorderPG": {
        'strategy':     "xpath",
        'value':        "(//li[@id='SC_HOME'])[1]",
        'raw':          "xpath:=(//li[@id='SC_HOME'])[1]",
        'element_type': "element",
    },
    # element
    "Tabstrip_ReferralsRewards": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Referrals &amp; Rewards",
        'raw':          "innerhtml:=Referrals &amp; Rewards",
        'element_type': "element",
    },
    # tab
    "TabStrip_Referrals": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Referrals",
        'raw':          "innerhtml:=Referrals",
        'element_type': "tab",
    },
    # element
    "Table_Referrals": {
        'strategy':     "acc_name",
        'value':        "Loading...\u00a0Customer Number\u00a0Name\u00a0SQL Order #\u00a0Order #\u00a0Date Enrolled",
        'raw':          "acc_name:=Loading...\u00a0Customer Number\u00a0Name\u00a0SQL Order #\u00a0Order #\u00a0Date Enrolled",
        'element_type': "element",
    },
    # input
    "edit_ContactLastNameSR": {
        'strategy':     "xpath",
        'value':        "//a[@rn='ContactLastName']",
        'raw':          "xpath:=//a[@rn='ContactLastName']",
        'element_type': "input",
    },
    # link
    "lnk_siebelLastName": {
        'strategy':     "xpath",
        'value':        "//input[@id='cd-Last-Name']",
        'raw':          "xpath:=//input[@id='cd-Last-Name']",
        'element_type': "link",
    },
    # element
    "WebEle_LastnameContact": {
        'strategy':     "xpath",
        'value':        "//input[@id='cd-Last-Name']",
        'raw':          "xpath:=//input[@id='cd-Last-Name']",
        'element_type': "element",
    },
    # input
    "edit_ContactLastNameWO": {
        'strategy':     "xpath",
        'value':        "//a[@name='ContactLastName']",
        'raw':          "xpath:=//a[@name='ContactLastName']",
        'element_type': "input",
    },
    # button
    "btn_BookWarning": {
        'strategy':     "xpath",
        'value':        "//button[@id='SN-Book-Warning-yes']",
        'raw':          "xpath:=//button[@id='SN-Book-Warning-yes']",
        'element_type': "button",
    },
    # button
    "btn_ClickOKInteractive": {
        'strategy':     "xpath",
        'value':        "(//button[@id='SN-Warranty-Coverage-yes-cnfrm-ok'])[2]",
        'raw':          "xpath:=(//button[@id='SN-Warranty-Coverage-yes-cnfrm-ok'])[2]",
        'element_type': "button",
    },
    # button
    "btn_CancelReserveDates": {
        'strategy':     "xpath",
        'value':        "//button[@rn='Idcancel']",
        'raw':          "xpath:=//button[@rn='Idcancel']",
        'element_type': "button",
    },
    # button
    "WebBtn_EngagementBtn": {
        'strategy':     "unknown",
        'value':        "outertext:=360 Engagement",
        'raw':          "outertext:=360 Engagement",
        'element_type': "button",
    },
    # link
    "WebLink_NotesTab": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Notes",
        'raw':          "innerhtml:=Notes",
        'element_type': "link",
    },
    # input
    "WebEdit_CustomerEng": {
        'strategy':     "xpath",
        'value':        "//textarea[@aria-label='Customer Engagement']",
        'raw':          "xpath:=//textarea[@aria-label='Customer Engagement']",
        'element_type': "input",
    },
    # element
    "WebElement_NoteDescrption": {
        'strategy':     "xpath",
        'value':        "//div[@class='siebui-list-textareactrl-nofocus']",
        'raw':          "Xpath:=//div[@class='siebui-list-textareactrl-nofocus']",
        'element_type': "element",
    },
    # button
    "Btn_NewSalesOrder": {
        'strategy':     "html_id",
        'value':        "SC-360-SalesOrder",
        'raw':          "html id:=SC-360-SalesOrder",
        'element_type': "button",
    },
    # button
    "Btn_ContactNewOrder": {
        'strategy':     "xpath",
        'value':        "//button[text()='New Sales Order']",
        'raw':          "xpath:=//button[text()='New Sales Order']",
        'element_type': "button",
    },
    # input
    "Edit_EnterSKU": {
        'strategy':     "html_id",
        'value':        "sc_searchtext",
        'raw':          "html id:=sc_searchtext",
        'element_type': "input",
    },
    # button
    "Btn_AddToOrder": {
        'strategy':     "html_id",
        'value':        "SC_addtoorder_button",
        'raw':          "html id:=SC_addtoorder_button",
        'element_type': "button",
    },
    # button
    "Btn_Next_1": {
        'strategy':     "xpath",
        'value':        "//button[@rn='DoneConfig']",
        'raw':          "xpath:=//button[@rn='DoneConfig']",
        'element_type': "button",
    },
    # button
    "Btn_Next_2": {
        'strategy':     "xpath",
        'value':        "//button[text()='Next']",
        'raw':          "xpath:=//button[text()='Next']",
        'element_type': "button",
    },
    # button
    "Btn_ProceedNext": {
        'strategy':     "html_id",
        'value':        "sc-proceed",
        'raw':          "html id:=sc-proceed",
        'element_type': "button",
    },
    # list
    "list_DeliveryTier": {
        'strategy':     "html_id",
        'value':        "Delivery-Tier",
        'raw':          "html id:=Delivery-Tier",
        'element_type': "list",
    },
    # button
    "Btn_ShipValidate_Next": {
        'strategy':     "html_id",
        'value':        "SC-ship-validate-order",
        'raw':          "html id:=SC-ship-validate-order",
        'element_type': "button",
    },
    # element
    "wbElement_SaveExitOrdr": {
        'strategy':     "innertext",
        'value':        "Save & exit",
        'raw':          "innertext:=Save & exit",
        'element_type': "element",
    },
    # button
    "btn_GoToActivities": {
        'strategy':     "unknown",
        'value':        "html id := sc-goto-activities",
        'raw':          "html id := sc-goto-activities",
        'element_type': "button",
    },
    # element
    "lst_ThirdLevelView": {
        'strategy':     "acc_name",
        'value':        "Third Level View Bar,name:=select",
        'raw':          "acc_name:=Third Level View Bar,name:=select",
        'element_type': "element",
    },
    # input
    "edit_PaymentStatus": {
        'strategy':     "acc_name",
        'value':        "Payment Status",
        'raw':          "acc_name:=Payment Status",
        'element_type': "input",
    },
    # input
    "edit_AdmnAccountNum": {
        'strategy':     "acc_name",
        'value':        "Account Number",
        'raw':          "acc_name:=Account Number",
        'element_type': "input",
    },
    # link
    "link_ContactPhone": {
        'strategy':     "xpath",
        'value':        "//p[@id='SC-phone']",
        'raw':          "xpath:=//p[@id='SC-phone']",
        'element_type': "link",
    },
    # link
    "link_ContactEmail": {
        'strategy':     "xpath",
        'value':        "//p[@id='S-Email']",
        'raw':          "xpath:=//p[@id='S-Email']",
        'element_type': "link",
    },
    # link
    "link_ManualDiscount": {
        'strategy':     "xpath",
        'value':        "//a[@rn='Sitemap.SC Manual Discount View']",
        'raw':          "xpath:=//a[@rn='Sitemap.SC Manual Discount View']",
        'element_type': "link",
    },
    # button
    "btn_AccLookUp": {
        'strategy':     "unknown",
        'value':        "html id := SC-finance-lookup, innertext := Account Lookup",
        'raw':          "html id := SC-finance-lookup, innertext := Account Lookup",
        'element_type': "button",
    },
    # button
    "btn_FinanceLookUp": {
        'strategy':     "xpath",
        'value':        "//button[@title='Payment Lines List:Account LookUp']",
        'raw':          "xpath:=//button[@title='Payment Lines List:Account LookUp']",
        'element_type': "button",
    },
    # input
    "edit_FiananceList": {
        'strategy':     "xpath",
        'value':        "//input[@name='Payment_Method']",
        'raw':          "xpath:=//input[@name='Payment_Method']",
        'element_type': "input",
    },
    # input
    "edit_AccPhoneNumber": {
        'strategy':     "unknown",
        'value':        "html id := fin-phoneNumber",
        'raw':          "html id := fin-phoneNumber",
        'element_type': "input",
    },
    # button
    "btn_AccLookupsubmit": {
        'strategy':     "unknown",
        'value':        "html id := SC-FinLookup-Submit",
        'raw':          "html id := SC-FinLookup-Submit",
        'element_type': "button",
    },
    # button
    "btn_AccLookupAccept": {
        'strategy':     "unknown",
        'value':        "html id := SC-FinLookup-Accept",
        'raw':          "html id := SC-FinLookup-Accept",
        'element_type': "button",
    },
    # button
    "btn_AddManualDiscount": {
        'strategy':     "acc_name",
        'value':        " Manual Discounts List:New",
        'raw':          "acc_name:= Manual Discounts List:New",
        'element_type': "button",
    },
    # element
    "lst_CancelReason": {
        'strategy':     "xpath",
        'value':        " //SELECT[@id='SC-Cancel-item-SelectBox']",
        'raw':          "xpath:= //SELECT[@id='SC-Cancel-item-SelectBox']",
        'element_type': "element",
    },
    # button
    "btn_YesCancel": {
        'strategy':     "unknown",
        'value':        "html id := SC-cancel-item-yes-button",
        'raw':          "html id := SC-cancel-item-yes-button",
        'element_type': "button",
    },
    # button
    "btn_BackshipingSO": {
        'strategy':     "unknown",
        'value':        "html id := SC-Ship-BackToProducts, class:= b-to-prod",
        'raw':          "html id := SC-Ship-BackToProducts, class:= b-to-prod",
        'element_type': "button",
    },
    # element
    "WbElement_EditAddress": {
        'strategy':     "unknown",
        'value':        "class:=SC-360-edit, html id :=SC-360-customer-details-edit",
        'raw':          "class:=SC-360-edit, html id :=SC-360-customer-details-edit",
        'element_type': "element",
    },
    # element
    "image_EditAddress": {
        'strategy':     "unknown",
        'value':        "class:=mvg-icon, html id :=MVG, image type:= Plain Image",
        'raw':          "class:=mvg-icon, html id :=MVG, image type:= Plain Image",
        'element_type': "element",
    },
    # element
    "table_ContactAddr": {
        'strategy':     "xpath",
        'value':        " //DIV[@id='sieb-ui-popup-mvg-available']/FORM[1]/TABLE[1]",
        'raw':          "xpath:= //DIV[@id='sieb-ui-popup-mvg-available']/FORM[1]/TABLE[1]",
        'element_type': "element",
    },
    # input
    "edit_SearchValue": {
        'strategy':     "acc_name",
        'value':        "Starting with, xpath:= //SPAN[4]/INPUT[1]",
        'raw':          "acc_name:=Starting with, xpath:= //SPAN[4]/INPUT[1]",
        'element_type': "input",
    },
    # button
    "btn_AddressListGO": {
        'strategy':     "xpath",
        'value':        " //button[@rn='PopupQueryExecute' and @type='button' and @data-display='Go' and @title='Add Address List:Go' and @aria-label='Add Address List:Go']",
        'raw':          "xpath:= //button[@rn='PopupQueryExecute' and @type='button' and @data-display='Go' and @title='Add Address List:Go' and @aria-label='Add Address List:Go']",
        'element_type': "button",
    },
    # element
    "lst_StreetAddress": {
        'strategy':     "unknown",
        'value':        "class:= siebui-icon-dropdown applet-form-combo applet-list-combo",
        'raw':          "class:= siebui-icon-dropdown applet-form-combo applet-list-combo",
        'element_type': "element",
    },
    # element
    "lst_EditStreetAddr": {
        'strategy':     "xpath",
        'value':        " //INPUT[@rn='PopupQueryCombobox']",
        'raw':          "xpath:= //INPUT[@rn='PopupQueryCombobox']",
        'element_type': "element",
    },
    # table
    "tbl_Street": {
        'strategy':     "unknown",
        'value':        "column names:=NewQueryGoCancel;Find:Starting with:Go1 - 10 of 12+",
        'raw':          "column names:=NewQueryGoCancel;Find:Starting with:Go1 - 10 of 12+",
        'element_type': "table",
    },
    # button
    "btn_clsContactAdres": {
        'strategy':     "unknown",
        'value':        "class:=ui-dialog-titlebar-close",
        'raw':          "class:=ui-dialog-titlebar-close",
        'element_type': "button",
    },
    # button
    "btn_RightsideArrow": {
        'strategy':     "xpath",
        'value':        "//span/button[@type='button' and  @title = 'Contact Addresses List:Add >']",
        'raw':          "xpath:=//span/button[@type='button' and  @title = 'Contact Addresses List:Add >']",
        'element_type': "button",
    },
    # element
    "WbElement_SaveAddress360": {
        'strategy':     "unknown",
        'value':        "class:=SC-vali-img",
        'raw':          "class:=SC-vali-img",
        'element_type': "element",
    },
    # element
    "element_SaleLocation": {
        'strategy':     "html_id",
        'value':        "SC_Salelocationid",
        'raw':          "html id:=SC_Salelocationid",
        'element_type': "element",
    },
    # element
    "element_SalesOrder": {
        'strategy':     "html_id",
        'value':        "SC-OrderId",
        'raw':          "html id:=SC-OrderId",
        'element_type': "element",
    },
    # element
    "element_PaymentSaleLocation": {
        'strategy':     "html_id",
        'value':        "storename",
        'raw':          "html id:=storename",
        'element_type': "element",
    },
    # button
    "btn_SaveExitYes": {
        'strategy':     "html_id",
        'value':        "sc-saveexit-yes",
        'raw':          "html id:=sc-saveexit-yes",
        'element_type': "button",
    },
    # input
    "edit_OrderSaleLocation": {
        'strategy':     "html_id",
        'value':        "SC_Salelocationid",
        'raw':          "html id:=SC_Salelocationid",
        'element_type': "input",
    },
    # button
    "btn_CreateQuoteSalesOrd": {
        'strategy':     "html_id",
        'value':        "createsalesquote",
        'raw':          "html id:=createsalesquote",
        'element_type': "button",
    },
    # button
    "btn_ScFailButton": {
        'strategy':     "xpath",
        'value':        "//button[@id='SC-CF-failure-button']",
        'raw':          "xpath:=//button[@id='SC-CF-failure-button']",
        'element_type': "button",
    },
    # link
    "link_ErroFound": {
        'strategy':     "xpath",
        'value':        "//p[@id='shippingserrno']",
        'raw':          "xpath:=//p[@id='shippingserrno']",
        'element_type': "link",
    },
    # element
    "text_BunkieBoardError": {
        'strategy':     "xpath",
        'value':        "//div[@id='SC-ship-item']",
        'raw':          "xpath:=//div[@id='SC-ship-item']",
        'element_type': "element",
    },
    # input
    "edit_SearchSiteMap": {
        'strategy':     "unknown",
        'value':        "html id := sitemapFilterInput",
        'raw':          "html id := sitemapFilterInput",
        'element_type': "input",
    },
    # link
    "link_AllSalesOrdAcrossOrg": {
        'strategy':     "unknown",
        'value':        "text := All Sales Orders across Organizations, innerhtml :=All Sales Orders across Organizations ",
        'raw':          "text := All Sales Orders across Organizations, innerhtml :=All Sales Orders across Organizations ",
        'element_type': "link",
    },
    # input
    "edit_SearchStartwith": {
        'strategy':     "acc_name",
        'value':        "Starting with, title:=Starting with",
        'raw':          "acc_name:=Starting with, title:=Starting with",
        'element_type': "input",
    },
    # button
    "btn_SiteMapListGo": {
        'strategy':     "xpath",
        'value':        "(//button[@title='Sales Orders List:Go'])[2]",
        'raw':          "xpath:=(//button[@title='Sales Orders List:Go'])[2]",
        'element_type': "button",
    },
    # input
    "edit_BillToAddressNative": {
        'strategy':     "acc_name",
        'value':        "Bill To Address",
        'raw':          "acc_name:=Bill To Address",
        'element_type': "input",
    },
    # element
    "webElement_BillToAddressApplet": {
        'strategy':     "xpath",
        'value':        "(//span[@aria-label='Press F2 for Selection Field'])[3]",
        'raw':          "xpath:=(//span[@aria-label='Press F2 for Selection Field'])[3]",
        'element_type': "element",
    },
    # button
    "btn_CancelAddresTbl": {
        'strategy':     "xpath",
        'value':        "//button[@data-display='Cancel' and @tabindex='0' and @title='Address List:Cancel' and @aria-label='Address List:Cancel' and @rn='CloseApplet' ]",
        'raw':          "xpath:=//button[@data-display='Cancel' and @tabindex='0' and @title='Address List:Cancel' and @aria-label='Address List:Cancel' and @rn='CloseApplet' ]",
        'element_type': "button",
    },
    # element
    "webElement_ShipToAddressApplet": {
        'strategy':     "xpath",
        'value':        "(//span[@aria-label='Press F2 for Selection Field'])[4]",
        'raw':          "xpath:=(//span[@aria-label='Press F2 for Selection Field'])[4]",
        'element_type': "element",
    },
    # table
    "tbl_ContactList": {
        'strategy':     "xpath",
        'value':        "//table[@summary='Member Contact List Applet']",
        'raw':          "xpath:=//table[@summary='Member Contact List Applet']",
        'element_type': "table",
    },
    # table
    "tbl_SleepNumberRewards": {
        'strategy':     "xpath",
        'value':        "//table[@summary='Sleep Number Rewards']",
        'raw':          "xpath:=//table[@summary='Sleep Number Rewards']",
        'element_type': "table",
    },
    # tab
    "TabStrip_ServiceOrder": {
        'strategy':     "innertext",
        'value':        "Service Orders, class:=ui-tabs-anchor",
        'raw':          "innertext:=Service Orders, class:=ui-tabs-anchor",
        'element_type': "tab",
    },
    # tab
    "TabStrip_WarrantyProdRpl": {
        'strategy':     "unknown",
        'value':        " xpath:=//li[@un='Warranty/Prod Rplc Order']/a[@id='ui-id-402']",
        'raw':          " xpath:=//li[@un='Warranty/Prod Rplc Order']/a[@id='ui-id-402']",
        'element_type': "tab",
    },
    # button
    "btn_SNGiftCARD": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Sleep Number Gift Card, html id := giftcard-payment",
        'raw':          "innerhtml:=Sleep Number Gift Card, html id := giftcard-payment",
        'element_type': "button",
    },
    # element
    "edt_SNGiftCard": {
        'strategy':     "html_id",
        'value':        " giftcardNumber",
        'raw':          "html id:= giftcardNumber",
        'element_type': "element",
    },
    # element
    "edt_SNCardPin": {
        'strategy':     "unknown",
        'value':        "html id := giftcardPIN",
        'raw':          "html id := giftcardPIN",
        'element_type': "element",
    },
    # button
    "btn_SNGiftCARDBalance": {
        'strategy':     "unknown",
        'value':        "html id := SC-check-card-balance",
        'raw':          "html id := SC-check-card-balance",
        'element_type': "button",
    },
    # button
    "btn_SNGiftCARDAuthorize": {
        'strategy':     "xpath",
        'value':        "//button[@id='SC-giftcard']",
        'raw':          "xpath:=//button[@id='SC-giftcard']",
        'element_type': "button",
    },
    # button
    "btn_PaymentSelectType": {
        'strategy':     "unknown",
        'value':        "html id := SC-gift-payment",
        'raw':          "html id := SC-gift-payment",
        'element_type': "button",
    },
    # button
    "btn_OKSelectType": {
        'strategy':     "unknown",
        'value':        "acc_name := Pick Payment Type List:OK",
        'raw':          "acc_name := Pick Payment Type List:OK",
        'element_type': "button",
    },
    # element
    "ele_SearchResults": {
        'strategy':     "innertext",
        'value':        ".*results",
        'raw':          "innertext:=.*results",
        'element_type': "element",
    },
    # image
    "img_Click": {
        'strategy':     "xpath",
        'value':        "//picture/img",
        'raw':          "xpath:=//picture/img",
        'element_type': "image",
    },
    # button
    "btn_SO_GetArrivalDates": {
        'strategy':     "xpath",
        'value':        " //button[@id='SN-Ava-Dates']",
        'raw':          "xpath:= //button[@id='SN-Ava-Dates']",
        'element_type': "button",
    },
    # button
    "btn_OKReviseReason": {
        'strategy':     "acc_name",
        'value':        " Revision Reasons Form:OK",
        'raw':          "acc_name:= Revision Reasons Form:OK",
        'element_type': "button",
    },
    # element
    "List_NoHDSR": {
        'strategy':     "html_id",
        'value':        "SC-SO-UnSchedule-item-SelectBox",
        'raw':          "html id:=SC-SO-UnSchedule-item-SelectBox",
        'element_type': "element",
    },
    # button
    "btn_GenReceipt_Yes": {
        'strategy':     "xpath",
        'value':        "(//button[@id='SC-generate-receipt'])[2]",
        'raw':          "xpath:=(//button[@id='SC-generate-receipt'])[2]",
        'element_type': "button",
    },
    # element
    "ele_OrderNumber": {
        'strategy':     "xpath",
        'value':        "//p[@id='SC_Order_Number']",
        'raw':          "xpath:=//p[@id='SC_Order_Number']",
        'element_type': "element",
    },
    # element
    "WebEle_ShipingerrorDownarrow": {
        'strategy':     "unknown",
        'value':        "id:=SC-ship-arrow]",
        'raw':          "id:=SC-ship-arrow]",
        'element_type': "element",
    },
    # element
    "WebElement_StoreLocation": {
        'strategy':     "html_id",
        'value':        " SC-add-store-location",
        'raw':          "html id:= SC-add-store-location",
        'element_type': "element",
    },
    # input
    "WebEdit_SCStoreSearch": {
        'strategy':     "unknown",
        'value':        "html id := SC-Store-Search",
        'raw':          "html id := SC-Store-Search",
        'element_type': "input",
    },
    # button
    "WebButton_StoreSelect": {
        'strategy':     "unknown",
        'value':        "html id :=SC-selectstore, innertext:= Select Store",
        'raw':          "html id :=SC-selectstore, innertext:= Select Store",
        'element_type': "button",
    },
    # element
    "WebTable_StoreChange": {
        'strategy':     "xpath",
        'value':        "//table[@class='SC-table'][.//*[@id='store1']]",
        'raw':          "xpath:=//table[@class='SC-table'][.//*[@id='store1']]",
        'element_type': "element",
    },
    # button
    "WebBtn_ApplyFinance": {
        'strategy':     "xpath",
        'value':        "//button[@id='SC-financeapp' and @class= 'orange-btn no-margin']",
        'raw':          "Xpath:=//button[@id='SC-financeapp' and @class= 'orange-btn no-margin']",
        'element_type': "button",
    },
    # element
    "WebElement_NewApplication": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-add-CA-btn']/span",
        'raw':          "Xpath:=//*[@id='SC-add-CA-btn']/span",
        'element_type': "element",
    },
    # input
    "WebEdit_EmailFortiva": {
        'strategy':     "html_id",
        'value':        "SC_Email",
        'raw':          "html id:=SC_Email",
        'element_type': "input",
    },
    # button
    "WebBtn_NextFortiva": {
        'strategy':     "html_id",
        'value':        "sc_goto_gotoreview",
        'raw':          "html id:=sc_goto_gotoreview",
        'element_type': "button",
    },
    # element
    "WebElement_ErrorLabel": {
        'strategy':     "unknown",
        'value':        "class:=tooltip-inner, innertext:=Please enter an Email Address ",
        'raw':          "class:=tooltip-inner, innertext:=Please enter an Email Address ",
        'element_type': "element",
    },
    # button
    "WebBtn_CancelFotivaApplication": {
        'strategy':     "innertext",
        'value':        "Cancel",
        'raw':          "innertext:=Cancel",
        'element_type': "button",
    },
    # button
    "WebBtn_FinancingCustmr360": {
        'strategy':     "unknown",
        'value':        "html id := SC-360-Finance",
        'raw':          "html id := SC-360-Finance",
        'element_type': "button",
    },
    # image
    "WebImage_AcceptFotivaApp": {
        'strategy':     "html_id",
        'value':        "accept0, class:=SC-CA-Authorize, alt:=Authorize",
        'raw':          "html id:=accept0, class:=SC-CA-Authorize, alt:=Authorize",
        'element_type': "image",
    },
    # input
    "WebEdit_OTPFortiva": {
        'strategy':     "unknown",
        'value':        "class:=form-control uid-input, html id:=sc_uid_input, kind:=singleline, placeholder:=Enter 6-digit UID",
        'raw':          "class:=form-control uid-input, html id:=sc_uid_input, kind:=singleline, placeholder:=Enter 6-digit UID",
        'element_type': "input",
    },
    # button
    "WebBtn_OTPok": {
        'strategy':     "xpath",
        'value':        "//BUTTON[@id='sc_uid_ok_btn']",
        'raw':          "xpath:=//BUTTON[@id='sc_uid_ok_btn']",
        'element_type': "button",
    },
    # button
    "WebBtn_FortivaAccLookup": {
        'strategy':     "html_id",
        'value':        "SC-Fortiva-Submit, innertext:=Fortiva Account Lookup",
        'raw':          "html id:=SC-Fortiva-Submit, innertext:=Fortiva Account Lookup",
        'element_type': "button",
    },
    # button
    "WebBtn_AcceptOfferClose": {
        'strategy':     "unknown",
        'value':        "class:= close SC-close-popup blue-bg",
        'raw':          "class:= close SC-close-popup blue-bg",
        'element_type': "button",
    },
    # element
    "WebElmnt_AccptOff": {
        'strategy':     "unknown",
        'value':        "innerhtml:=You should have received an email at the email address you provided, containing all financing options and terms\\.  This email also contains the consent to electronic disclosures and the Cardholder Agreement that will contain all the terms and conditions that will govern the applicant\u2019s account\\.  Please read the email and attached documents\\.  If you agree, please provide me with the six digit offer code from the email\\.",
        'raw':          "innerhtml:=You should have received an email at the email address you provided, containing all financing options and terms\\.  This email also contains the consent to electronic disclosures and the Cardholder Agreement that will contain all the terms and conditions that will govern the applicant\u2019s account\\.  Please read the email and attached documents\\.  If you agree, please provide me with the six digit offer code from the email\\.",
        'element_type': "element",
    },
    # element
    "WebElmnt_EditStatus": {
        'strategy':     "unknown",
        'value':        "class:=edit-status-block ",
        'raw':          "class:=edit-status-block ",
        'element_type': "element",
    },
    # element
    "WebEle_AuthLabel": {
        'strategy':     "xpath",
        'value':        "//*[@id='financing-payment-details']",
        'raw':          "xpath:=//*[@id='financing-payment-details']",
        'element_type': "element",
    },
    # element
    "WebEle_ErrorText": {
        'strategy':     "html_id",
        'value':        "Fortiva-Err-Text",
        'raw':          "html id:=Fortiva-Err-Text",
        'element_type': "element",
    },
    # button
    "WebBtn_ErrorOK": {
        'strategy':     "html_id",
        'value':        "SC-Fortiva-Error-ok",
        'raw':          "html id:=SC-Fortiva-Error-ok",
        'element_type': "button",
    },
    # element
    "Webbtn_FortivaLookupMthd": {
        'strategy':     "html_id",
        'value':        "SC-Fortiva-Submit",
        'raw':          "html id:=SC-Fortiva-Submit",
        'element_type': "element",
    },
    # element
    "Webbtn_AccLookUpAccept": {
        'strategy':     "html_id",
        'value':        "SC-FinLookup-Accept",
        'raw':          "html id:=SC-FinLookup-Accept",
        'element_type': "element",
    },
    # element
    "WebElement_BillToPhone": {
        'strategy':     "xpath",
        'value':        "//div[@class='sc-address']/p[@id='SC-phone']",
        'raw':          "xpath:=//div[@class='sc-address']/p[@id='SC-phone']",
        'element_type': "element",
    },
    # element
    "WebElement_BillToEmail": {
        'strategy':     "xpath",
        'value':        "//div[@class='sc-address']/p[@id='S-Email']",
        'raw':          "xpath:=//div[@class='sc-address']/p[@id='S-Email']",
        'element_type': "element",
    },
    # element
    "WebElement_BillToAddress": {
        'strategy':     "xpath",
        'value':        "//select[@id='bill-address-new']",
        'raw':          "xpath:=//select[@id='bill-address-new']",
        'element_type': "element",
    },
    # image
    "WebImage_SaveExit": {
        'strategy':     "xpath",
        'value':        "//div[@id='saveandexit']",
        'raw':          "xpath:=//div[@id='saveandexit']",
        'element_type': "image",
    },
    # button
    "WebBtn_EditApplication": {
        'strategy':     "unknown",
        'value':        "class:=edit-app, file name:=edit\\.png",
        'raw':          "class:=edit-app, file name:=edit\\.png",
        'element_type': "button",
    },
    # element
    "WebList_FinAppDetailsStatus": {
        'strategy':     "html_id",
        'value':        "SC-CA-Status, html tag:=SELECT, class:=aff-input",
        'raw':          "html id:=SC-CA-Status, html tag:=SELECT, class:=aff-input",
        'element_type': "element",
    },
    # button
    "WebBtn_FinAppEditStatus": {
        'strategy':     "html_id",
        'value':        "SC-CA-manualUpdate-close, class:=close SC-close-popup blue-bg",
        'raw':          "html id:=SC-CA-manualUpdate-close, class:=close SC-close-popup blue-bg",
        'element_type': "button",
    },
    # element
    "WebStrip_ActivityTab": {
        'strategy':     "unknown",
        'value':        "all items:=360 Degree OUI;Activities;Service Request;Assets;Attachments;Referrals & Rewards;Finance OUI;Notes;Calendar;Activity Plans",
        'raw':          "all items:=360 Degree OUI;Activities;Service Request;Assets;Attachments;Referrals & Rewards;Finance OUI;Notes;Calendar;Activity Plans",
        'element_type': "element",
    },
    # link
    "WebLink_Activties": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Activities",
        'raw':          "innerhtml:=Activities",
        'element_type': "link",
    },
    # element
    "Webelement_ArrowBtn": {
        'strategy':     "html_id",
        'value':        "SC-ship-arrow",
        'raw':          "html id:=SC-ship-arrow",
        'element_type': "element",
    },
    # button
    "WebBtn_ShippingBackBtn": {
        'strategy':     "html_id",
        'value':        "SC-Ship-BackToProducts",
        'raw':          "html id:=SC-Ship-BackToProducts",
        'element_type': "button",
    },
    # button
    "WebBtn_360EngagementBtn": {
        'strategy':     "unknown",
        'value':        "title:=Activities List:360 Engagement",
        'raw':          "title:=Activities List:360 Engagement",
        'element_type': "button",
    },
    # link
    "WebLink_PublicNotes": {
        'strategy':     "xpath",
        'value':        " //a[normalize-space()='Public Notes']",
        'raw':          "xpath:= //a[normalize-space()='Public Notes']",
        'element_type': "link",
    },
    # element
    "WebList_AddNewAddress": {
        'strategy':     "xpath",
        'value':        "//*[@id='2Ship-ShipToAddress']",
        'raw':          "Xpath:=//*[@id='2Ship-ShipToAddress']",
        'element_type': "element",
    },
    # element
    "Webedit_AddAddress": {
        'strategy':     "html_id",
        'value':        "SC-SO-Ship-NA-Address",
        'raw':          "html id:=SC-SO-Ship-NA-Address",
        'element_type': "element",
    },
    # element
    "Webedit_AddCity": {
        'strategy':     "html_id",
        'value':        "SC-SO-Ship-NA-City",
        'raw':          "html id:=SC-SO-Ship-NA-City",
        'element_type': "element",
    },
    # element
    "Webedit_AddState": {
        'strategy':     "html_id",
        'value':        "SC-SO-Ship-NA-State",
        'raw':          "html id:=SC-SO-Ship-NA-State",
        'element_type': "element",
    },
    # element
    "Webedit_AddZipcode": {
        'strategy':     "html_id",
        'value':        "SC-SO-Ship-NA-ZipCode",
        'raw':          "html id:=SC-SO-Ship-NA-ZipCode",
        'element_type': "element",
    },
    # button
    "WebBtn_SaveAddress": {
        'strategy':     "html_id",
        'value':        "SC-SO-Ship-SaveNewAddress",
        'raw':          "html id:=SC-SO-Ship-SaveNewAddress",
        'element_type': "button",
    },
    # element
    "WebList_BasedeliveryTier": {
        'strategy':     "html_id",
        'value':        "2Delivery-Tier",
        'raw':          "html id:=2Delivery-Tier",
        'element_type': "element",
    },
    # image
    "WebImage_SkuDetails": {
        'strategy':     "xpath",
        'value':        "//IMG\\[@id=",
        'raw':          "xpath:=//IMG\\[@id=",
        'element_type': "image",
    },
    # element
    "WebElement_ShippingAdd": {
        'strategy':     "xpath",
        'value':        "//label[text()='ship to address:']/following-sibling::label[@class='SC-order-item-value no-margin']",
        'raw':          "Xpath:=//label[text()='ship to address:']/following-sibling::label[@class='SC-order-item-value no-margin']",
        'element_type': "element",
    },
    # link
    "WebLink_AssetTab": {
        'strategy':     "innertext",
        'value':        "Assets",
        'raw':          "innertext:=Assets",
        'element_type': "link",
    },
    # element
    "WebList_ProtPlanLineDesc": {
        'strategy':     "xpath",
        'value':        "(//select[@title='line-desc'])[1]",
        'raw':          "xpath:=(//select[@title='line-desc'])[1]",
        'element_type': "element",
    },
    # element
    "WebTable_AssetTab": {
        'strategy':     "xpath",
        'value':        "//table[.//tbody[@id='Assets-Body']]",
        'raw':          "xpath:=//table[.//tbody[@id='Assets-Body']]",
        'element_type': "element",
    },
    # button
    "WebBtn_AssetAddOnclosingBtn": {
        'strategy':     "xpath",
        'value':        "(//button[contains(@class,'SC-close-popup')])[2]",
        'raw':          "xpath:=(//button[contains(@class,'SC-close-popup')])[2]",
        'element_type': "button",
    },
    # button
    "WebBtn_ProceedGoDiscount": {
        'strategy':     "unknown",
        'value':        "title:=Pick Promotion List:OK",
        'raw':          "title:=Pick Promotion List:OK",
        'element_type': "button",
    },
    # element
    "WebElemnt_Discount": {
        'strategy':     "xpath",
        'value':        "(//p[contains(@class,'item-value')])[3]",
        'raw':          "xpath:=(//p[contains(@class,'item-value')])[3]",
        'element_type': "element",
    },
    # element
    "WebElemnt_PaymentDisct": {
        'strategy':     "xpath",
        'value':        " //p[text()='Total Product Line Discounts:']/following-sibling::p",
        'raw':          "xpath:= //p[text()='Total Product Line Discounts:']/following-sibling::p",
        'element_type': "element",
    },
    # element
    "WebElement_OrderDiscount": {
        'strategy':     "xpath",
        'value':        " //label[contains(normalize-space(),'line discount')]/following-sibling::label[@class='SC-order-item-value no-margin']",
        'raw':          "xpath:= //label[contains(normalize-space(),'line discount')]/following-sibling::label[@class='SC-order-item-value no-margin']",
        'element_type': "element",
    },
    # button
    "WebBtn_CouponEditBtn": {
        'strategy':     "xpath",
        'value':        "(//button[contains(@class,'prodcouponhtml') and normalize-space()='Edit'])[1]",
        'raw':          "Xpath:=(//button[contains(@class,'prodcouponhtml') and normalize-space()='Edit'])[1]",
        'element_type': "button",
    },
    # button
    "WebBtn_CouponEditSecondBtn": {
        'strategy':     "xpath",
        'value':        "(//button[contains(@class,'prodcouponhtml')])[2]",
        'raw':          "xpath:=(//button[contains(@class,'prodcouponhtml')])[2]",
        'element_type': "button",
    },
    # element
    "WebElement_NetPriceSku": {
        'strategy':     "xpath",
        'value':        "(//p[@class='item-value link-bg SC-order-line'])[1]",
        'raw':          "Xpath:=(//p[@class='item-value link-bg SC-order-line'])[1]",
        'element_type': "element",
    },
    # element
    "webElement_NetPriceSecondSku": {
        'strategy':     "xpath",
        'value':        "(//p[@class='item-value link-bg SC-order-line'])[2]",
        'raw':          "xpath:=(//p[@class='item-value link-bg SC-order-line'])[2]",
        'element_type': "element",
    },
    # element
    "WebElement_TotalLineDiscount": {
        'strategy':     "xpath",
        'value':        "//label[@id='topdisc']",
        'raw':          "xpath:=//label[@id='topdisc']",
        'element_type': "element",
    },
    # element
    "Webelement_TotalLineDiscountTwo": {
        'strategy':     "xpath",
        'value':        "(//p[@class='Order-value'])[2]",
        'raw':          "xpath:=(//p[@class='Order-value'])[2]",
        'element_type': "element",
    },
    # element
    "WebELement_DiscountSecondValue": {
        'strategy':     "xpath",
        'value':        "(//p[@class='item-value'])[4]",
        'raw':          "xpath:=(//p[@class='item-value'])[4]",
        'element_type': "element",
    },
    # element
    "Webelement_SummaryDiscountValue": {
        'strategy':     "xpath",
        'value':        "(//p[contains(@class,'Order-value')])[2]",
        'raw':          "xpath:=(//p[contains(@class,'Order-value')])[2]",
        'element_type': "element",
    },
    # link
    "WebLink_ListOfValues": {
        'strategy':     "xpath",
        'value':        "//a[@rn='Sitemap.List of Values View' and @un='List of Values']",
        'raw':          "xpath:=//a[@rn='Sitemap.List of Values View' and @un='List of Values']",
        'element_type': "link",
    },
    # button
    "WebButton_Searchquery": {
        'strategy':     "xpath",
        'value':        "//button[@rn='NewQuery' and @un='Query']",
        'raw':          "xpath:=//button[@rn='NewQuery' and @un='Query']",
        'element_type': "button",
    },
    # button
    "WebButton_GoQuery": {
        'strategy':     "xpath",
        'value':        " //button[@rn='ExecuteQuery']",
        'raw':          "xpath:= //button[@rn='ExecuteQuery']",
        'element_type': "button",
    },
    # button
    "WebBtn_SummaryPGsaveexit": {
        'strategy':     "html_id",
        'value':        "savenexit",
        'raw':          "html id:=savenexit",
        'element_type': "button",
    },
    # element
    "Weblink_AllSalesOrd": {
        'strategy':     "xpath",
        'value':        "  //a[@ot='SiebWebSitemapView'][@un='All Sales Orders across Organizations']",
        'raw':          "xpath:=  //a[@ot='SiebWebSitemapView'][@un='All Sales Orders across Organizations']",
        'element_type': "element",
    },
    # input
    "WebEdit_ALLSalesord": {
        'strategy':     "xpath",
        'value':        " //input[@un='Starting with']",
        'raw':          "xpath:= //input[@un='Starting with']",
        'element_type': "input",
    },
    # element
    "webBtn_GOsaleord": {
        'strategy':     "xpath",
        'value':        "  //button[@ot='Button'][@rn='PopupQueryExecute']",
        'raw':          "xpath:=  //button[@ot='Button'][@rn='PopupQueryExecute']",
        'element_type': "element",
    },
    # element
    "WebList_Salesordernative": {
        'strategy':     "xpath",
        'value':        " //select[@rn='SiebVisList']//option[@rn='Order Entry - All Orders Across Organizations View (Sales)']",
        'raw':          "xpath:= //select[@rn='SiebVisList']//option[@rn='Order Entry - All Orders Across Organizations View (Sales)']",
        'element_type': "element",
    },
    # input
    "WebEdit_ShipRDC": {
        'strategy':     "xpath",
        'value':        " //input[@rn='SC Ship From RDC']",
        'raw':          "xpath:= //input[@rn='SC Ship From RDC']",
        'element_type': "input",
    },
    # button
    "WebBtn_SearchAdminProd": {
        'strategy':     "xpath",
        'value':        "  (//button[@rn='NewQuery' and @ot='Button'])[2]",
        'raw':          "xpath:=  (//button[@rn='NewQuery' and @ot='Button'])[2]",
        'element_type': "button",
    },
    # input
    "WebEdit_SKUAdminProd": {
        'strategy':     "xpath",
        'value':        "  //input[@type='text' and @aria-label='SKU #']",
        'raw':          "xpath:=  //input[@type='text' and @aria-label='SKU #']",
        'element_type': "input",
    },
    # button
    "WebBtn_SKUsearchGO": {
        'strategy':     "unknown",
        'value':        "acc_name := Product Form:Go, title := Product Form:Go",
        'raw':          "acc_name := Product Form:Go, title := Product Form:Go",
        'element_type': "button",
    },
    # element
    "WebCheckBoxHD": {
        'strategy':     "acc_name",
        'value':        " HD Eligible",
        'raw':          "acc_name:= HD Eligible",
        'element_type': "element",
    },
    # link
    "lnk_ManualdiscountRes": {
        'strategy':     "html_id",
        'value':        "prod-discounts",
        'raw':          "html id:=prod-discounts",
        'element_type': "link",
    },
    # element
    "Scheduled_Start_Date": {
        'strategy':     "acc_name",
        'value':        "Scheduled Start Date",
        'raw':          "acc_name:=Scheduled Start Date",
        'element_type': "element",
    },
    # element
    "Scheduled_End_Date": {
        'strategy':     "acc_name",
        'value':        "Scheduled End Date",
        'raw':          "acc_name:=Scheduled End Date",
        'element_type': "element",
    },
    # link
    "link_AdministrationPricing": {
        'strategy':     "xpath",
        'value':        "(//a[@rn='Sitemap.Pricing Administration Screen'])[1]",
        'raw':          "xpath:=(//a[@rn='Sitemap.Pricing Administration Screen'])[1]",
        'element_type': "link",
    },
    # element
    "txt_ExceptionDiscountMsg": {
        'strategy':     "xpath",
        'value':        "//span[text()='Manual Discounts have not been setup for this line']",
        'raw':          "xpath:=//span[text()='Manual Discounts have not been setup for this line']",
        'element_type': "element",
    },
    # button
    "btn_DiscountingMsg_Ok": {
        'strategy':     "xpath",
        'value':        "//button[@id='SC-No-Manual-Dis']",
        'raw':          "xpath:=//button[@id='SC-No-Manual-Dis']",
        'element_type': "button",
    },
    # link
    "WebLink_OrderLines": {
        'strategy':     "xpath",
        'value':        "//a[@class='ui-tabs-anchor' and @data-tabindex='tabScreen2' and text()='Order Lines']",
        'raw':          "xpath:=//a[@class='ui-tabs-anchor' and @data-tabindex='tabScreen2' and text()='Order Lines']",
        'element_type': "link",
    },
    # element
    "WebTab_Assets_ServOrd": {
        'strategy':     "xpath",
        'value':        "\t//li[@rn='SC Exchange Order Step Asset View']",
        'raw':          "xpath:=\t//li[@rn='SC Exchange Order Step Asset View']",
        'element_type': "element",
    },
    # element
    "WebTab_Accounts": {
        'strategy':     "xpath",
        'value':        "//li[@id='SC_ACCOUNTS' and text()='Accounts']",
        'raw':          "xpath:=//li[@id='SC_ACCOUNTS' and text()='Accounts']",
        'element_type': "element",
    },
    # button
    "WebButton_SearchActivties": {
        'strategy':     "xpath",
        'value':        "//button[@aria-label='Activities List:Query']",
        'raw':          "xpath:=//button[@aria-label='Activities List:Query']",
        'element_type': "button",
    },
    # button
    "WebButton_AuthorizeAccountg": {
        'strategy':     "xpath",
        'value':        "//button[@id='SC-accounting']",
        'raw':          "xpath:=//button[@id='SC-accounting']",
        'element_type': "button",
    },
    # element
    "WebElement_Authorized": {
        'strategy':     "unknown",
        'value':        "xpath :=//p[text()='Authorized']",
        'raw':          "xpath :=//p[text()='Authorized']",
        'element_type': "element",
    },
    # input
    "WebEdit_FinCVVSalesOrd": {
        'strategy':     "unknown",
        'value':        "html id :=financecvv",
        'raw':          "html id :=financecvv",
        'element_type': "input",
    },
    # button
    "WebButton_PaymentTypeOK": {
        'strategy':     "unknown",
        'value':        "acc_name :=Pick Payment Type List:OK",
        'raw':          "acc_name :=Pick Payment Type List:OK",
        'element_type': "button",
    },
    # element
    "WebList_ChangeAddress": {
        'strategy':     "html_id",
        'value':        "1Ship-ShipToAddress",
        'raw':          "html id:=1Ship-ShipToAddress",
        'element_type': "element",
    },
    # link
    "lnk_AdminProduct": {
        'strategy':     "xpath",
        'value':        "(//a[text()='Administration - Product'])[1]",
        'raw':          "xpath:=(//a[text()='Administration - Product'])[1]",
        'element_type': "link",
    },
    # input
    "Edit_Source": {
        'strategy':     "xpath",
        'value':        "//input[@title='Find']",
        'raw':          "xpath:=//input[@title='Find']",
        'element_type': "input",
    },
    # input
    "Edit_SourceValue": {
        'strategy':     "xpath",
        'value':        "//input[@title='Starting with']",
        'raw':          "xpath:=//input[@title='Starting with']",
        'element_type': "input",
    },
    # button
    "Btn_QueryGo": {
        'strategy':     "xpath",
        'value':        "//button[@rn='PopupQueryExecute']",
        'raw':          "xpath:=//button[@rn='PopupQueryExecute']",
        'element_type': "button",
    },
    # link
    "link_Recommendations": {
        'strategy':     "xpath",
        'value':        "//a[text()='Recommendations']",
        'raw':          "xpath:=//a[text()='Recommendations']",
        'element_type': "link",
    },
    # button
    "btn_ProductFormQuery": {
        'strategy':     "xpath",
        'value':        "//button[@title='Product Form:Query']",
        'raw':          "xpath:=//button[@title='Product Form:Query']",
        'element_type': "button",
    },
    # button
    "btn_ProductFormGo": {
        'strategy':     "xpath",
        'value':        "//button[@title='Product Form:Go']",
        'raw':          "xpath:=//button[@title='Product Form:Go']",
        'element_type': "button",
    },
    # input
    "edit_ProductSKU": {
        'strategy':     "xpath",
        'value':        "//input[@un='SKU #']",
        'raw':          "xpath:=//input[@un='SKU #']",
        'element_type': "input",
    },
    # list
    "list_EligibleStates": {
        'strategy':     "xpath",
        'value':        "//UL[@role='combobox']",
        'raw':          "xpath:=//UL[@role='combobox']",
        'element_type': "list",
    },
    # element
    "wbElement_ReviewFix": {
        'strategy':     "unknown",
        'value':        "innerhtml:= Please review and fix your order details before proceeding., class:=SC-span-width add-margin",
        'raw':          "innerhtml:= Please review and fix your order details before proceeding., class:=SC-span-width add-margin",
        'element_type': "element",
    },
    # button
    "btn_ErrorReviewFixOK": {
        'strategy':     "unknown",
        'value':        "class:=SC-ok-button, html id:= SC-CF-failure-button",
        'raw':          "class:=SC-ok-button, html id:= SC-CF-failure-button",
        'element_type': "button",
    },
    # element
    "wbElement_ErrorSelectBox": {
        'strategy':     "unknown",
        'value':        "class:= SC-error-select-box, html id:=SC-select-ship-item",
        'raw':          "class:= SC-error-select-box, html id:=SC-select-ship-item",
        'element_type': "element",
    },
    # element
    "wbElement_ErrorMessage": {
        'strategy':     "xpath",
        'value':        "//a[@class='SC-shipping-error']",
        'raw':          "xpath:=//a[@class='SC-shipping-error']",
        'element_type': "element",
    },
    # element
    "Webstrip_Recommandation": {
        'strategy':     "unknown",
        'value':        " xpath:=//li[@rn = 'Product Recommendations Admin View']",
        'raw':          " xpath:=//li[@rn = 'Product Recommendations Admin View']",
        'element_type': "element",
    },
    # button
    "WebButton_SearchProduct": {
        'strategy':     "xpath",
        'value':        "//button[@title='Product Form:Query']",
        'raw':          "xpath:=//button[@title='Product Form:Query']",
        'element_type': "button",
    },
    # element
    "Table_Product": {
        'strategy':     "xpath",
        'value':        "(//table[@data-siebel-form-table='true' and contains(@class, 'GridBack') and @datatable='0'])[1]",
        'raw':          "xpath:=(//table[@data-siebel-form-table='true' and contains(@class, 'GridBack') and @datatable='0'])[1]",
        'element_type': "element",
    },
    # input
    "WebEdit_LongDesc": {
        'strategy':     "xpath",
        'value':        "//textarea[@aria-label='Long Description' and @maxlength='1999']",
        'raw':          "xpath:=//textarea[@aria-label='Long Description' and @maxlength='1999']",
        'element_type': "input",
    },
    # button
    "WebButton_AddNewItem": {
        'strategy':     "xpath",
        'value':        " //button[@title='Recommended Products List:New']",
        'raw':          "xpath:= //button[@title='Recommended Products List:New']",
        'element_type': "button",
    },
    # link
    "WebLink_AdminPricing": {
        'strategy':     "xpath",
        'value':        "//a[@id='s_a_14' and @name='s_a_14' and text()='Administration - Pricing']",
        'raw':          "xpath:=//a[@id='s_a_14' and @name='s_a_14' and text()='Administration - Pricing']",
        'element_type': "link",
    },
    # link
    "WebLink_BMSM": {
        'strategy':     "xpath",
        'value':        "//a[@id='s_smc_1403' and text()='Buy More Save More']",
        'raw':          "xpath:=//a[@id='s_smc_1403' and text()='Buy More Save More']",
        'element_type': "link",
    },
    # button
    "WebButton_AddnewRecord": {
        'strategy':     "xpath",
        'value':        " //button[span[text()='New']], title:= Spend More, Save More List:New ,acc_name:=Spend More, Save More List:New, xpath:=//button[@title='Spend More, Save More List:New']",
        'raw':          "xpath:= //button[span[text()='New']], title:= Spend More, Save More List:New ,acc_name:=Spend More, Save More List:New, xpath:=//button[@title='Spend More, Save More List:New']",
        'element_type': "button",
    },
    # button
    "WebButton_deleteRecord": {
        'strategy':     "xpath",
        'value':        "//button[@type='button' and @name='s_1_1_15_0' and @data-display='Delete']",
        'raw':          "xpath:=//button[@type='button' and @name='s_1_1_15_0' and @data-display='Delete']",
        'element_type': "button",
    },
    # button
    "btn_AddNewLineItem": {
        'strategy':     "acc_name",
        'value':        "Line Items List:New",
        'raw':          "acc_name:=Line Items List:New",
        'element_type': "button",
    },
    # element
    "tabStripLineItems": {
        'strategy':     "unknown",
        'value':        "all items:=More Info;Line Items;Warranty/Prod Rplc Order;Activities;Line Item Shipping Detail;Attachments;Validation Errors;Payments;Catalog;Line Items Pricing Waterfall;Assets;Home Delivery SR;Shipment Tracking",
        'raw':          "all items:=More Info;Line Items;Warranty/Prod Rplc Order;Activities;Line Item Shipping Detail;Attachments;Validation Errors;Payments;Catalog;Line Items Pricing Waterfall;Assets;Home Delivery SR;Shipment Tracking",
        'element_type': "element",
    },
    # element
    "webMenu_ApplicationToolBar": {
        'strategy':     "acc_name",
        'value':        "Application Toolbar, class:=siebui-toolbar",
        'raw':          "acc_name:=Application Toolbar, class:=siebui-toolbar",
        'element_type': "element",
    },
    # button
    "btn_MyReports": {
        'strategy':     "unknown",
        'value':        "class:=appletButton, title:=Run Report:Go to My Reports",
        'raw':          "class:=appletButton, title:=Run Report:Go to My Reports",
        'element_type': "button",
    },
    # element
    "lst_MyReports": {
        'strategy':     "unknown",
        'value':        "all items:= My Reports;My Team's Reports;All Reports",
        'raw':          "all items:= My Reports;My Team's Reports;All Reports",
        'element_type': "element",
    },
    # element
    "edt_ReportName": {
        'strategy':     "acc_name",
        'value':        "Find, name:=s_1_1_1_0",
        'raw':          "acc_name:=Find, name:=s_1_1_1_0",
        'element_type': "element",
    },
    # element
    "edt_ServiceOrderNum": {
        'strategy':     "acc_name",
        'value':        "Starting with, name:=s_1_1_2_0",
        'raw':          "acc_name:=Starting with, name:=s_1_1_2_0",
        'element_type': "element",
    },
    # button
    "btn_ListGo": {
        'strategy':     "acc_name",
        'value':        "My Reports List:Go, name:= Go",
        'raw':          "acc_name:=My Reports List:Go, name:= Go",
        'element_type': "button",
    },
    # element
    "wbElement_Report": {
        'strategy':     "xpath",
        'value':        "//img[@rn='Reports']",
        'raw':          "xpath:=//img[@rn='Reports']",
        'element_type': "element",
    },
    # button
    "btn_Warranty_Payment_TypeSearch": {
        'strategy':     "xpath",
        'value':        "//span[@id='s_6_1_22_0_icon']",
        'raw':          "xpath:=//span[@id='s_6_1_22_0_icon']",
        'element_type': "button",
    },
    # element
    "edt_DeliveryType": {
        'strategy':     "acc_name",
        'value':        "Delivery Type",
        'raw':          "acc_name:=Delivery Type",
        'element_type': "element",
    },
    # input
    "edit_SKUNumber2InTable": {
        'strategy':     "html_id",
        'value':        "index_Product",
        'raw':          "html id:=index_Product",
        'element_type': "input",
    },
    # element
    "ele_lineRef": {
        'strategy':     "html_id",
        'value':        "index_s_3_l_SC_Line_Ref_Number",
        'raw':          "html id:=index_s_3_l_SC_Line_Ref_Number",
        'element_type': "element",
    },
    # input
    "edit_lineRef": {
        'strategy':     "html_id",
        'value':        "index_SC_Line_Ref_Number",
        'raw':          "html id:=index_SC_Line_Ref_Number",
        'element_type': "input",
    },
    # input
    "edit_OrderNumberFieldSR": {
        'strategy':     "acc_name",
        'value':        " Order Number",
        'raw':          "acc_name:= Order Number",
        'element_type': "input",
    },
    # button
    "btn_NextSaleOrder": {
        'strategy':     "unknown",
        'value':        "html id := SC-proced-payments",
        'raw':          "html id := SC-proced-payments",
        'element_type': "button",
    },
    # element
    "lst_ReasonSkuDelete": {
        'strategy':     "unknown",
        'value':        "all items:= ;Competitor offers lower price;Fulfillment Issue;Credit Issue;Customer Changed Mind;No Reason;Lost/Damaged;System Update , html id:=SC-Cancel-item-SelectBox",
        'raw':          "all items:= ;Competitor offers lower price;Fulfillment Issue;Credit Issue;Customer Changed Mind;No Reason;Lost/Damaged;System Update , html id:=SC-Cancel-item-SelectBox",
        'element_type': "element",
    },
    # element
    "wbElement_OrderNumberSO": {
        'strategy':     "unknown",
        'value':        "html id :=SC_Order_Number",
        'raw':          "html id :=SC_Order_Number",
        'element_type': "element",
    },
    # link
    "lnk_auditTrail": {
        'strategy':     "xpath",
        'value':        "//a[text()='Audit Trail']",
        'raw':          "xpath:=//a[text()='Audit Trail']",
        'element_type': "link",
    },
    # input
    "edit_SR_SubStatus": {
        'strategy':     "acc_name",
        'value':        "Sub Status",
        'raw':          "acc_name:=Sub Status",
        'element_type': "input",
    },
    # link
    "lnk_SDD_Calendar": {
        'strategy':     "xpath",
        'value':        "//a[text()='Field Service SDD Calendar']",
        'raw':          "xpath:=//a[text()='Field Service SDD Calendar']",
        'element_type': "link",
    },
    # link
    "lnk_newHubShip": {
        'strategy':     "xpath",
        'value':        "//button[@title='Schedule Delivery Date Cal List:New']",
        'raw':          "xpath:=//button[@title='Schedule Delivery Date Cal List:New']",
        'element_type': "link",
    },
    # button
    "btn_BookNowOverride": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Request Form:Book Now Override']",
        'raw':          "xpath:=//button[@title='Service Request Form:Book Now Override']",
        'element_type': "button",
    },
    # element
    "ele_NextRecord": {
        'strategy':     "xpath",
        'value':        "//td[@class='ui-pg-button ui-corner-all']//span[@title='Next record set']",
        'raw':          "xpath:=//td[@class='ui-pg-button ui-corner-all']//span[@title='Next record set']",
        'element_type': "element",
    },
    # input
    "edit_BillToEmail": {
        'strategy':     "acc_name",
        'value':        " Bill To Email",
        'raw':          "acc_name:= Bill To Email",
        'element_type': "input",
    },
    # input
    "edit_BillToMobile": {
        'strategy':     "acc_name",
        'value':        " Mobile Phone",
        'raw':          "acc_name:= Mobile Phone",
        'element_type': "input",
    },
    # element
    "wbElement_AssetRelated": {
        'strategy':     "xpath",
        'value':        " //DIV[@id='sc-manual-asset-parent']/LABEL[1]",
        'raw':          "xpath:= //DIV[@id='sc-manual-asset-parent']/LABEL[1]",
        'element_type': "element",
    },
    # table
    "tbl_AssetServiceOr": {
        'strategy':     "xpath",
        'value':        " //div[@id='sc-manual-table-OA']//table",
        'raw':          "xpath:= //div[@id='sc-manual-table-OA']//table",
        'element_type': "table",
    },
    # button
    "btn_NextPageAsset": {
        'strategy':     "html_id",
        'value':        "SCNextOA",
        'raw':          "html id:=SCNextOA",
        'element_type': "button",
    },
    # button
    "btn_DeleteProdOwned": {
        'strategy':     "acc_name",
        'value':        "Line Items List:Delete",
        'raw':          "acc_name:=Line Items List:Delete",
        'element_type': "button",
    },
    # link
    "lnk_Totals": {
        'strategy':     "xpath",
        'value':        "//LI[@role='tab']/A[normalize-space()='Totals']",
        'raw':          "xpath:=//LI[@role='tab']/A[normalize-space()='Totals']",
        'element_type': "link",
    },
    # button
    "btn_SearchManualdiscount": {
        'strategy':     "acc_name",
        'value':        "  Manual Discounts List:Query",
        'raw':          "acc_name:=  Manual Discounts List:Query",
        'element_type': "button",
    },
    # button
    "btn_QuerySearchManualdisc": {
        'strategy':     "acc_name",
        'value':        " Manual Discounts List:Go",
        'raw':          "acc_name:= Manual Discounts List:Go",
        'element_type': "button",
    },
    # table
    "tbl_AssestAttributesHeader": {
        'strategy':     "xpath",
        'value':        "//table[@aria-labelledby='gbox_s_2_l']",
        'raw':          "xpath:=//table[@aria-labelledby='gbox_s_2_l']",
        'element_type': "table",
    },
    # input
    "edit_taxAmount": {
        'strategy':     "acc_name",
        'value':        "Tax Amount",
        'raw':          "acc_name:=Tax Amount",
        'element_type': "input",
    },
    # input
    "edit_CurrentTaxAmount": {
        'strategy':     "acc_name",
        'value':        "Current Tax Value",
        'raw':          "acc_name:=Current Tax Value",
        'element_type': "input",
    },
    # input
    "WebEdit_FinCVV": {
        'strategy':     "acc_name",
        'value':        " CVV2",
        'raw':          "acc_name:= CVV2",
        'element_type': "input",
    },
    # link
    "WebLink_Discounts": {
        'strategy':     "xpath",
        'value':        "(//a[text()='Discounts']), innertext:=Discounts",
        'raw':          "xpath:=(//a[text()='Discounts']), innertext:=Discounts",
        'element_type': "link",
    },
    # element
    "DiscountDetailsListQuery": {
        'strategy':     "xpath",
        'value':        "//button[@title='Discount Details List:Query']",
        'raw':          "xpath:=//button[@title='Discount Details List:Query']",
        'element_type': "element",
    },
    # link
    "link_DiscountDetails": {
        'strategy':     "xpath",
        'value':        "//a[text()='Discount Details' and @rn='Sitemap.SC Ship Pricer Bundle Discount Item View']",
        'raw':          "xpath:=//a[text()='Discount Details' and @rn='Sitemap.SC Ship Pricer Bundle Discount Item View']",
        'element_type': "link",
    },
    # button
    "btn_NewAccount": {
        'strategy':     "xpath",
        'value':        " //div[@id='add-acc-account']",
        'raw':          "xpath:= //div[@id='add-acc-account']",
        'element_type': "button",
    },
    # input
    "edit_AccountName": {
        'strategy':     "name",
        'value':        "accountname",
        'raw':          "name:=accountname",
        'element_type': "input",
    },
    # input
    "edit_AccountAddress": {
        'strategy':     "html_id",
        'value':        "SCAccAddress, xpath:= //input[@id='SCAccAddress']",
        'raw':          "html id:=SCAccAddress, xpath:= //input[@id='SCAccAddress']",
        'element_type': "input",
    },
    # input
    "edit_AccountCity": {
        'strategy':     "xpath",
        'value':        " //input[@id='SCAccCity']",
        'raw':          "xpath:= //input[@id='SCAccCity']",
        'element_type': "input",
    },
    # input
    "edit_AccountPostalCode": {
        'strategy':     "xpath",
        'value':        " //input[@id='SCAccPostalCode']",
        'raw':          "xpath:= //input[@id='SCAccPostalCode']",
        'element_type': "input",
    },
    # input
    "edit_AccountState": {
        'strategy':     "xpath",
        'value':        " //select[@id='SCAccState']",
        'raw':          "xpath:= //select[@id='SCAccState']",
        'element_type': "input",
    },
    # input
    "edit_AccountCountry": {
        'strategy':     "xpath",
        'value':        " //select[@id='SCAccCountry']",
        'raw':          "xpath:= //select[@id='SCAccCountry']",
        'element_type': "input",
    },
    # input
    "edit_AccountPhNumber": {
        'strategy':     "xpath",
        'value':        " //input[@id='SCAccPhoneNumber']",
        'raw':          "xpath:= //input[@id='SCAccPhoneNumber']",
        'element_type': "input",
    },
    # input
    "edit_AccountEmail": {
        'strategy':     "html_id",
        'value':        " Email, name:=emailEmpty",
        'raw':          "html id:= Email, name:=emailEmpty",
        'element_type': "input",
    },
    # button
    "btn_NewAccNext": {
        'strategy':     "xpath",
        'value':        "//button[@id='gotoAccountCustomer']",
        'raw':          "xpath:=//button[@id='gotoAccountCustomer']",
        'element_type': "button",
    },
    # element
    "lst_CustomerType": {
        'strategy':     "unknown",
        'value':        "html id := CustomerType",
        'raw':          "html id := CustomerType",
        'element_type': "element",
    },
    # element
    "lst_CustomerSubtype": {
        'strategy':     "unknown",
        'value':        "html id := CustomerSubtype",
        'raw':          "html id := CustomerSubtype",
        'element_type': "element",
    },
    # element
    "lst_PaymentTerms": {
        'strategy':     "unknown",
        'value':        "html id := PaymentTerms",
        'raw':          "html id := PaymentTerms",
        'element_type': "element",
    },
    # element
    "lst_PreferredContactMethod": {
        'strategy':     "unknown",
        'value':        "html id := PreferredContactMethod",
        'raw':          "html id := PreferredContactMethod",
        'element_type': "element",
    },
    # element
    "wbElement_DoNotMail": {
        'strategy':     "unknown",
        'value':        "xpath := //label[@class='SC-input editable' and @for='dn']",
        'raw':          "xpath := //label[@class='SC-input editable' and @for='dn']",
        'element_type': "element",
    },
    # element
    "wbElement_DoNotCall": {
        'strategy':     "unknown",
        'value':        "xpath := //label[@class='SC-input editable' and @for='dnt']",
        'raw':          "xpath := //label[@class='SC-input editable' and @for='dnt']",
        'element_type': "element",
    },
    # element
    "lst_PriceList": {
        'strategy':     "unknown",
        'value':        "html id := PriceList",
        'raw':          "html id := PriceList",
        'element_type': "element",
    },
    # button
    "btn_SaveCreateAcc": {
        'strategy':     "unknown",
        'value':        "html id := createAccount",
        'raw':          "html id := createAccount",
        'element_type': "button",
    },
    # button
    "btn_NewSalesOrderAcc": {
        'strategy':     "unknown",
        'value':        "xpath := //Button[text()='New Sales Order']",
        'raw':          "xpath := //Button[text()='New Sales Order']",
        'element_type': "button",
    },
    # input
    "edit_ShipToZipCode": {
        'strategy':     "acc_name",
        'value':        "Ship To Zip Code",
        'raw':          "acc_name:=Ship To Zip Code",
        'element_type': "input",
    },
    # link
    "lnk_LineItems": {
        'strategy':     "innertext",
        'value':        "Line Items,name:=Line Items",
        'raw':          "innertext:=Line Items,name:=Line Items",
        'element_type': "link",
    },
    # link
    "lnk_ServiceOrders": {
        'strategy':     "innertext",
        'value':        "Service Orders",
        'raw':          "innertext:=Service Orders",
        'element_type': "link",
    },
    # button
    "btn_Submit_ServiceOrder": {
        'strategy':     "acc_name",
        'value':        "Service Order Details Form:Submit,innertext:=Submit",
        'raw':          "acc_name:=Service Order Details Form:Submit,innertext:=Submit",
        'element_type': "button",
    },
    # element
    "edt_FinanceAccountNumber": {
        'strategy':     "html_id",
        'value':        "financeaccountnumber",
        'raw':          "html id:=financeaccountnumber",
        'element_type': "element",
    },
    # element
    "edt_AccountNumberServiceOrder": {
        'strategy':     "acc_name",
        'value':        "Account Number",
        'raw':          "acc_name:=Account Number",
        'element_type': "element",
    },
    # link
    "link_PaymentTypes": {
        'strategy':     "xpath",
        'value':        "//a[text()='Payment Types']",
        'raw':          "xpath:=//a[text()='Payment Types']",
        'element_type': "link",
    },
    # button
    "btn_PaymentTypes_New": {
        'strategy':     "xpath",
        'value':        "//button[@title='Payment Types List:New']",
        'raw':          "xpath:=//button[@title='Payment Types List:New']",
        'element_type': "button",
    },
    # element
    "WebElement_ViewContact_PymntPage": {
        'strategy':     "html_id",
        'value':        "scnaviagtetext",
        'raw':          "html id:=scnaviagtetext",
        'element_type': "element",
    },
    # button
    "btn_SearchWebOrder": {
        'strategy':     "unknown",
        'value':        "role:= img, html id := svg",
        'raw':          "role:= img, html id := svg",
        'element_type': "button",
    },
    # input
    "edit_SearchSKUWO": {
        'strategy':     "acc_name",
        'value':        " Search our site",
        'raw':          "acc_name:= Search our site",
        'element_type': "input",
    },
    # button
    "btn_editsearchbtn": {
        'strategy':     "acc_name",
        'value':        "search, class:=navbar-search-submit absolute top-1/2 right-\\[7px\\] -translate-y-1/2 border-0 bg-transparent text-primary",
        'raw':          "acc_name:=search, class:=navbar-search-submit absolute top-1/2 right-\\[7px\\] -translate-y-1/2 border-0 bg-transparent text-primary",
        'element_type': "button",
    },
    # button
    "btn_CloseAdd": {
        'strategy':     "acc_name",
        'value':        "Close, abs_x:=1289, abs_y:=214",
        'raw':          "acc_name:=Close, abs_x:=1289, abs_y:=214",
        'element_type': "button",
    },
    # button
    "btn_AddToCart": {
        'strategy':     "innertext",
        'value':        " Add to cart",
        'raw':          "innertext:= Add to cart",
        'element_type': "button",
    },
    # button
    "btn_ContinueDelivry": {
        'strategy':     "innertext",
        'value':        " Continue to delivery",
        'raw':          "innertext:= Continue to delivery",
        'element_type': "button",
    },
    # button
    "btn_ContinuePayment": {
        'strategy':     "name",
        'value':        " Continue to payment",
        'raw':          "name:= Continue to payment",
        'element_type': "button",
    },
    # element
    "wbElement_Mattresses": {
        'strategy':     "xpath",
        'value':        "//a[@id='nav-dropdown-Mattresses']",
        'raw':          "xpath:=//a[@id='nav-dropdown-Mattresses']",
        'element_type': "element",
    },
    # link
    "lnk_ShopAllMattresses": {
        'strategy':     "name",
        'value':        "Shop All Mattresses",
        'raw':          "name:=Shop All Mattresses",
        'element_type': "link",
    },
    # element
    "wbElement_MattresssBase": {
        'strategy':     "unknown",
        'value':        "class:=overflow-hidden flex justify-center pt-5",
        'raw':          "class:=overflow-hidden flex justify-center pt-5",
        'element_type': "element",
    },
    # link
    "lnk_SelectedMattresses": {
        'strategy':     "xpath",
        'value':        "  (//a[@data-qa='line-item-name-Q1C1'])[1]] and //span[text()='Flexfit\u2122 1 Smart Base']//ancestor::div[@class='md:flex md:justify-between md:flex-row md:flex-nowrap md:grow']//a",
        'raw':          "xpath:=  (//a[@data-qa='line-item-name-Q1C1'])[1]] and //span[text()='Flexfit\u2122 1 Smart Base']//ancestor::div[@class='md:flex md:justify-between md:flex-row md:flex-nowrap md:grow']//a",
        'element_type': "link",
    },
    # link
    "lnk_NewClassicQueen": {
        'strategy':     "unknown",
        'value':        "file name:= noiizb4tbbz6dhhatrbj.png",
        'raw':          "file name:= noiizb4tbbz6dhhatrbj.png",
        'element_type': "link",
    },
    # button
    "btn_AddFlexfit_1": {
        'strategy':     "innertext",
        'value':        "Flexfit\u2122 1 Smart Base",
        'raw':          "innertext:=Flexfit\u2122 1 Smart Base",
        'element_type': "button",
    },
    # button
    "btn_AddFlexfit_2": {
        'strategy':     "innertext",
        'value':        "Flexfit\u2122 2 Smart Base",
        'raw':          "innertext:=Flexfit\u2122 2 Smart Base",
        'element_type': "button",
    },
    # input
    "WebEdit_EmailWebsiteOrd": {
        'strategy':     "html_id",
        'value':        "shipping-email",
        'raw':          "html id:=shipping-email",
        'element_type': "input",
    },
    # button
    "WebBtn_NextDelivery": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Next: Delivery, name:=Next: Delivery",
        'raw':          "innerhtml:=Next: Delivery, name:=Next: Delivery",
        'element_type': "button",
    },
    # button
    "WebBtn_NextPayment": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Next: Payment, name:=Next: Payment",
        'raw':          "innerhtml:=Next: Payment, name:=Next: Payment",
        'element_type': "button",
    },
    # button
    "WebBtn_PlaceOrder": {
        'strategy':     "xpath",
        'value':        "//button[@data-qa='place-order-adyen' and @data-element = 'Checkout payment: adyen' and normalize-space(text())='Place order']",
        'raw':          "xpath:=//button[@data-qa='place-order-adyen' and @data-element = 'Checkout payment: adyen' and normalize-space(text())='Place order']",
        'element_type': "button",
    },
    # element
    "WebElement_WebSiteSearchBTN": {
        'strategy':     "acc_name",
        'value':        "open search bar,xpath:=//button[@aria-label='open search bar']",
        'raw':          "acc_name:=open search bar,xpath:=//button[@aria-label='open search bar']",
        'element_type': "element",
    },
    # element
    "WebElement_WebSiteAddToCartBTN": {
        'strategy':     "xpath",
        'value':        "(//button[@data-qa='add-to-cart-btn'])[2], innerhtml:=Add to cart",
        'raw':          "xpath:=(//button[@data-qa='add-to-cart-btn'])[2], innerhtml:=Add to cart",
        'element_type': "element",
    },
    # element
    "WebElement_CreaditCard": {
        'strategy':     "innertext",
        'value':        "Credit card, outerhtml:=<span class=",
        'raw':          "innertext:=Credit card, outerhtml:=<span class=",
        'element_type': "element",
    },
    # element
    "wbElement_LineRef": {
        'strategy':     "xpath",
        'value':        "//label[text()='Mattress Line Num:']",
        'raw':          "xpath:=//label[text()='Mattress Line Num:']",
        'element_type': "element",
    },
    # button
    "btn_Delete": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Delete']",
        'raw':          "xpath:=//button[@title='Line Items List:Delete']",
        'element_type': "button",
    },
    # element
    "wbElement_errLineRef": {
        'strategy':     "xpath",
        'value':        "//ul[@id='shippingserros']",
        'raw':          "xpath:=//ul[@id='shippingserros']",
        'element_type': "element",
    },
    # element
    "wbElement_ExpandDVM": {
        'strategy':     "html_id",
        'value':        "SC-ship-arrow",
        'raw':          "html id:=SC-ship-arrow",
        'element_type': "element",
    },
    # element
    "wbElement_RefSku": {
        'strategy':     "xpath",
        'value':        "//div[@class='delete-title']//p[contains(@id,'prodtitle')]",
        'raw':          "xpath:=//div[@class='delete-title']//p[contains(@id,'prodtitle')]",
        'element_type': "element",
    },
    # element
    "lst_LineRef": {
        'strategy':     "xpath",
        'value':        "//select[@class='SC-SO-input inherit overflow' and @title='line-desc']",
        'raw':          "xpath:=//select[@class='SC-SO-input inherit overflow' and @title='line-desc']",
        'element_type': "element",
    },
    # element
    "table_AddonDetails": {
        'strategy':     "xpath",
        'value':        "//table[@id='Components-table']",
        'raw':          "xpath:=//table[@id='Components-table']",
        'element_type': "element",
    },
    # link
    "link_SiebelSalesOrderTab": {
        'strategy':     "xpath",
        'value':        "//a[text()='Sales Orders']",
        'raw':          "xpath:=//a[text()='Sales Orders']",
        'element_type': "link",
    },
    # link
    "link_SalesOrder": {
        'strategy':     "xpath",
        'value':        "//li[@id='SC_SALESORDERS']",
        'raw':          "xpath:=//li[@id='SC_SALESORDERS']",
        'element_type': "link",
    },
    # input
    "edit_SalesOrder": {
        'strategy':     "xpath",
        'value':        "//input[@id='ifield0']",
        'raw':          "xpath:=//input[@id='ifield0']",
        'element_type': "input",
    },
    # table
    "tblSalesOrder": {
        'strategy':     "html_id",
        'value':        "SC-table-salesorder-search",
        'raw':          "html id:=SC-table-salesorder-search",
        'element_type': "table",
    },
    # element
    "linkContacts": {
        'strategy':     "xpath",
        'value':        "//a[text()='Contacts']",
        'raw':          "xpath:=//a[text()='Contacts']",
        'element_type': "element",
    },
    # link
    "link_CreateSR": {
        'strategy':     "xpath",
        'value':        "//img[@id='sc-c-create-sr-btn']",
        'raw':          "xpath:=//img[@id='sc-c-create-sr-btn']",
        'element_type': "link",
    },
    # list
    "list_SR_Type": {
        'strategy':     "xpath",
        'value':        "//select[@id='SRSubType']",
        'raw':          "xpath:=//select[@id='SRSubType']",
        'element_type': "list",
    },
    # list
    "list_SR_Area": {
        'strategy':     "xpath",
        'value':        "//select[@id='SRArea']",
        'raw':          "xpath:=//select[@id='SRArea']",
        'element_type': "list",
    },
    # list
    "list_SR_SubArea": {
        'strategy':     "xpath",
        'value':        "//select[@id='SRSubArea']",
        'raw':          "xpath:=//select[@id='SRSubArea']",
        'element_type': "list",
    },
    # input
    "edit_SR_Desc": {
        'strategy':     "xpath",
        'value':        "//textarea[@id='SRDetailedDescription']",
        'raw':          "xpath:=//textarea[@id='SRDetailedDescription']",
        'element_type': "input",
    },
    # button
    "btn_SR_Submit": {
        'strategy':     "xpath",
        'value':        "//button[@id='SCcreateservicerequest']",
        'raw':          "xpath:=//button[@id='SCcreateservicerequest']",
        'element_type': "button",
    },
    # table
    "tbl_ServiceRequests": {
        'strategy':     "xpath",
        'value':        "//table[@id='sr-360-table']",
        'raw':          "xpath:=//table[@id='sr-360-table']",
        'element_type': "table",
    },
    # button
    "btn_WarrantyProdReplace": {
        'strategy':     "xpath",
        'value':        "//button[@title='Products and Services List:Warranty/Prod Replace']",
        'raw':          "xpath:=//button[@title='Products and Services List:Warranty/Prod Replace']",
        'element_type': "button",
    },
    # list
    "list_SR_SubType": {
        'strategy':     "xpath",
        'value':        "(//input[@un='Sub-Type'])[2]",
        'raw':          "xpath:=(//input[@un='Sub-Type'])[2]",
        'element_type': "list",
    },
    # input
    "edit_SR_TechnicalInstructions": {
        'strategy':     "xpath",
        'value':        "//textarea[@aria-label='Technician Instructions']",
        'raw':          "xpath:=//textarea[@aria-label='Technician Instructions']",
        'element_type': "input",
    },
    # button
    "btn_SR_Next": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Order Details Form:Next']",
        'raw':          "xpath:=//button[@title='Service Order Details Form:Next']",
        'element_type': "button",
    },
    # button
    "btn_Sr_LineItems_New": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:New']",
        'raw':          "xpath:=//button[@title='Line Items List:New']",
        'element_type': "button",
    },
    # button
    "btn_PickAsset": {
        'strategy':     "xpath",
        'value':        "//button[@title='Pick Asset List:OK']",
        'raw':          "xpath:=//button[@title='Pick Asset List:OK']",
        'element_type': "button",
    },
    # button
    "btn_LineItem_Next": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Next']",
        'raw':          "xpath:=//button[@title='Line Items List:Next']",
        'element_type': "button",
    },
    # button
    "btn_GenerateReplacement": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Generate Rplcmnt']",
        'raw':          "xpath:=//button[@title='Line Items List:Generate Rplcmnt']",
        'element_type': "button",
    },
    # button
    "btn_CalculateFreight": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Calculate Freight Charges']",
        'raw':          "xpath:=//button[@title='Line Items List:Calculate Freight Charges']",
        'element_type': "button",
    },
    # button
    "btn_Warranty_Verify": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Verify']",
        'raw':          "xpath:=//button[@title='Line Items List:Verify']",
        'element_type': "button",
    },
    # button
    "btn_Warranty_Payment_New": {
        'strategy':     "xpath",
        'value':        "//button[@title='Payment Lines List:New']",
        'raw':          "xpath:=//button[@title='Payment Lines List:New']",
        'element_type': "button",
    },
    # button
    "btn_Warranty_Payment_Number": {
        'strategy':     "xpath",
        'value':        "//input[@rn='Payment Account Number']",
        'raw':          "xpath:=//input[@rn='Payment Account Number']",
        'element_type': "button",
    },
    # button
    "btn_Warranty_Payment_Type": {
        'strategy':     "xpath",
        'value':        "//input[@rn='PaymentType']",
        'raw':          "xpath:=//input[@rn='PaymentType']",
        'element_type': "button",
    },
    # button
    "btn_PPType_OK": {
        'strategy':     "xpath",
        'value':        "//button[@title='Pick Payment Type List:OK']",
        'raw':          "xpath:=//button[@title='Pick Payment Type List:OK']",
        'element_type': "button",
    },
    # button
    "btn_Payment_Authorize": {
        'strategy':     "xpath",
        'value':        "//button[@title='Payment Details - Financing Form:Authorize']",
        'raw':          "xpath:=//button[@title='Payment Details - Financing Form:Authorize']",
        'element_type': "button",
    },
    # button
    "btn_Payment_Submit": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Order Details Form:Submit']",
        'raw':          "xpath:=//button[@title='Service Order Details Form:Submit']",
        'element_type': "button",
    },
    # input
    "edit_WarrantyStatus": {
        'strategy':     "xpath",
        'value':        "//input[@rn='Status']",
        'raw':          "xpath:=//input[@rn='Status']",
        'element_type': "input",
    },
    # button
    "btn_WarrantyArrivalDates": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Order Details Form:GetArrivalDates']",
        'raw':          "xpath:=//button[@title='Service Order Details Form:GetArrivalDates']",
        'element_type': "button",
    },
    # link
    "link_HomeDeliverySR": {
        'strategy':     "xpath",
        'value':        "//a[text()='Home Delivery SR']",
        'raw':          "xpath:=//a[text()='Home Delivery SR']",
        'element_type': "link",
    },
    # element
    "BunkieSKU": {
        'strategy':     "xpath",
        'value':        "//label[text()='S2I10']",
        'raw':          "xpath:=//label[text()='S2I10']",
        'element_type': "element",
    },
    # button
    "btn_AuthCreditcard": {
        'strategy':     "acc_name",
        'value':        "Payment Detail - Credit Card Form:Authorize",
        'raw':          "acc_name:=Payment Detail - Credit Card Form:Authorize",
        'element_type': "button",
    },
    # element
    "edt_PaymentLink": {
        'strategy':     "acc_name",
        'value':        "Payment Link",
        'raw':          "acc_name:=Payment Link",
        'element_type': "element",
    },
    # input
    "edit_CreditCardNum": {
        'strategy':     "xpath",
        'value':        "//INPUT[@id='pan']",
        'raw':          "xpath:=//INPUT[@id='pan']",
        'element_type': "input",
    },
    # input
    "edit_ExpiryMonth": {
        'strategy':     "acc_name",
        'value':        "expiryDate-month",
        'raw':          "acc_name:=expiryDate-month",
        'element_type': "input",
    },
    # input
    "edit_Expiryear": {
        'strategy':     "acc_name",
        'value':        "expiryDate-year",
        'raw':          "acc_name:=expiryDate-year",
        'element_type': "input",
    },
    # input
    "edit_CVCNum": {
        'strategy':     "html_id",
        'value':        "cvc, title:=Security Code",
        'raw':          "html id:=cvc, title:=Security Code",
        'element_type': "input",
    },
    # button
    "btn_MakePayment": {
        'strategy':     "html_id",
        'value':        "btn-cover, xpath:=//DIV[@id='btn-cover']",
        'raw':          "html id:=btn-cover, xpath:=//DIV[@id='btn-cover']",
        'element_type': "button",
    },
    # element
    "edt_statusCapture": {
        'strategy':     "acc_name",
        'value':        "Capture Status",
        'raw':          "acc_name:=Capture Status",
        'element_type': "element",
    },
    # button
    "btn_AuthoriseCash": {
        'strategy':     "acc_name",
        'value':        "Payment Details - Cash Form:Authorize",
        'raw':          "acc_name:=Payment Details - Cash Form:Authorize",
        'element_type': "button",
    },
    # input
    "edit_WarrantyOrder": {
        'strategy':     "xpath",
        'value':        "//input[@rn='OrderNumber']",
        'raw':          "xpath:=//input[@rn='OrderNumber']",
        'element_type': "input",
    },
    # link
    "link_ServiceOrderTab": {
        'strategy':     "xpath",
        'value':        "//li[@un='Service Orders']",
        'raw':          "xpath:=//li[@un='Service Orders']",
        'element_type': "link",
    },
    # link
    "link_PaymentOrder": {
        'strategy':     "xpath",
        'value':        "//li[@rn='Order Entry - Payment View']",
        'raw':          "xpath:=//li[@rn='Order Entry - Payment View']",
        'element_type': "link",
    },
    # link
    "link_PaymentAdmin": {
        'strategy':     "xpath",
        'value':        "//a[text()='Payment Detail - Admin']",
        'raw':          "xpath:=//a[text()='Payment Detail - Admin']",
        'element_type': "link",
    },
    # link
    "link_NewPaymentAdmin": {
        'strategy':     "xpath",
        'value':        "//button[@aria-label='Payment Detail - Admin Form:New']",
        'raw':          "xpath:=//button[@aria-label='Payment Detail - Admin Form:New']",
        'element_type': "link",
    },
    # input
    "edit_adminPaymentMethod": {
        'strategy':     "xpath",
        'value':        "//input[@aria-label = 'Payment Method']",
        'raw':          "xpath:=//input[@aria-label = 'Payment Method']",
        'element_type': "input",
    },
    # input
    "edit_adminPaymentStatus": {
        'strategy':     "xpath",
        'value':        "//input[@rn='SC Payment Status']",
        'raw':          "xpath:=//input[@rn='SC Payment Status']",
        'element_type': "input",
    },
    # button
    "btn_SOVerify": {
        'strategy':     "xpath",
        'value':        "//button[@title='Service Order Details Form:Verify']",
        'raw':          "xpath:=//button[@title='Service Order Details Form:Verify']",
        'element_type': "button",
    },
    # button
    "btn_adminSOSubmit": {
        'strategy':     "xpath",
        'value':        " //button[@aria-label = 'Service Order Details Form:Submit']",
        'raw':          "xpath:= //button[@aria-label = 'Service Order Details Form:Submit']",
        'element_type': "button",
    },
    # input
    "edit_PaymentDue": {
        'strategy':     "xpath",
        'value':        "//input[@rn='SC Total Balance Due']",
        'raw':          "xpath:=//input[@rn='SC Total Balance Due']",
        'element_type': "input",
    },
    # input
    "edit_AssetDesc": {
        'strategy':     "xpath",
        'value':        "//input[@rn='PopupQueryCombobox']",
        'raw':          "xpath:=//input[@rn='PopupQueryCombobox']",
        'element_type': "input",
    },
    # input
    "edit_AssetComSku": {
        'strategy':     "xpath",
        'value':        "//input[@rn='PopupQuerySrchspec']",
        'raw':          "xpath:=//input[@rn='PopupQuerySrchspec']",
        'element_type': "input",
    },
    # button
    "btn_AssetGo": {
        'strategy':     "xpath",
        'value':        "(//button[@rn='PopupQueryExecute'])[2]",
        'raw':          "xpath:=(//button[@rn='PopupQueryExecute'])[2]",
        'element_type': "button",
    },
    # button
    "btn_DeleteLine": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Delete']",
        'raw':          "xpath:=//button[@title='Line Items List:Delete']",
        'element_type': "button",
    },
    # button
    "btn_Customize": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List:Customize']",
        'raw':          "xpath:=//button[@title='Line Items List:Customize']",
        'element_type': "button",
    },
    # button
    "btn_Proceed": {
        'strategy':     "xpath",
        'value':        "//button[@un='Proceed']",
        'raw':          "xpath:=//button[@un='Proceed']",
        'element_type': "button",
    },
    # button
    "btn_Next": {
        'strategy':     "xpath",
        'value':        "//button[@un='Next']",
        'raw':          "xpath:=//button[@un='Next']",
        'element_type': "button",
    },
    # button
    "btn_LineItemsListMenu": {
        'strategy':     "xpath",
        'value':        "//button[@title='Line Items List: Menu']",
        'raw':          "xpath:=//button[@title='Line Items List: Menu']",
        'element_type': "button",
    },
    # link
    "link_RepriceAll": {
        'strategy':     "xpath",
        'value':        "//li[@data-caption='Reprice All']",
        'raw':          "xpath:=//li[@data-caption='Reprice All']",
        'element_type': "link",
    },
    # image
    "img_Discount": {
        'strategy':     "unknown",
        'value':        "class:=edit-icon SC-Discount-button",
        'raw':          "class:=edit-icon SC-Discount-button",
        'element_type': "image",
    },
    # element
    "wbElement_DiscountSaleOrder": {
        'strategy':     "unknown",
        'value':        "class:= scmanualdiscountlabel",
        'raw':          "class:= scmanualdiscountlabel",
        'element_type': "element",
    },
    # element
    "lst_ManualDiscReason": {
        'strategy':     "unknown",
        'value':        "all items:=Manual discount reason;Remove Manual Discount;Appease Customer Experience;Policy Adjustment;1/15 Year Warranty HD;Promo Adjustment;Sleep Expert Award Order;Sleep Pro Award Order;System Issue Adjustment;VIP Discount",
        'raw':          "all items:=Manual discount reason;Remove Manual Discount;Appease Customer Experience;Policy Adjustment;1/15 Year Warranty HD;Promo Adjustment;Sleep Expert Award Order;Sleep Pro Award Order;System Issue Adjustment;VIP Discount",
        'element_type': "element",
    },
    # element
    "lst_ManualDiscPercentage": {
        'strategy':     "unknown",
        'value':        "all items:= % Manual discount;5;10;15;20;25;30;40;50;75;90;100",
        'raw':          "all items:= % Manual discount;5;10;15;20;25;30;40;50;75;90;100",
        'element_type': "element",
    },
    # button
    "btn_ApplyDiscountManual": {
        'strategy':     "unknown",
        'value':        "class:= apply Applydisc",
        'raw':          "class:= apply Applydisc",
        'element_type': "button",
    },
    # button
    "btn_DiscountOK": {
        'strategy':     "unknown",
        'value':        "html id := SC-Ok-Discount",
        'raw':          "html id := SC-Ok-Discount",
        'element_type': "button",
    },
    # element
    "wbElement_TopDiscount": {
        'strategy':     "unknown",
        'value':        "html id := topdisc",
        'raw':          "html id := topdisc",
        'element_type': "element",
    },
    # element
    "wbElement_SummaryDiscount": {
        'strategy':     "xpath",
        'value':        "//div[@class='header-item header-first-item-width']//p[text()='DISCOUNTS']/following-sibling::p[@class='item-value']",
        'raw':          "xpath:=//div[@class='header-item header-first-item-width']//p[text()='DISCOUNTS']/following-sibling::p[@class='item-value']",
        'element_type': "element",
    },
    # button
    "btn_BackPaymentPage": {
        'strategy':     "unknown",
        'value':        "html id := backtoship, innertext:= Back",
        'raw':          "html id := backtoship, innertext:= Back",
        'element_type': "button",
    },
    # table
    "tblLineItems": {
        'strategy':     "xpath",
        'value':        "//table[contains(@summary,'Line Items')]",
        'raw':          "xpath:=//table[contains(@summary,'Line Items')]",
        'element_type': "table",
    },
    # table
    "tblLineItemHeaderAppeasement": {
        'strategy':     "xpath",
        'value':        "//div[text()='Manual Discount Amount']/ancestor::table",
        'raw':          "xpath:=//div[text()='Manual Discount Amount']/ancestor::table",
        'element_type': "table",
    },
    # link
    "link_RMALabelHistory": {
        'strategy':     "xpath",
        'value':        "//a[text()='RMA Label History']",
        'raw':          "xpath:=//a[text()='RMA Label History']",
        'element_type': "link",
    },
    # element
    "RMALabelHistoryList_Go": {
        'strategy':     "acc_name",
        'value':        "RMA Label History List:Go",
        'raw':          "acc_name:=RMA Label History List:Go",
        'element_type': "element",
    },
    # input
    "edit_StartingWith": {
        'strategy':     "xpath",
        'value':        "//input[@title='Starting with']",
        'raw':          "xpath:=//input[@title='Starting with']",
        'element_type': "input",
    },
    # link
    "lnk_ShimentTracking": {
        'strategy':     "xpath",
        'value':        "//a[text()='Shipment Tracking']",
        'raw':          "xpath:=//a[text()='Shipment Tracking']",
        'element_type': "link",
    },
    # button
    "btn_MyReportt": {
        'strategy':     "xpath",
        'value':        "'//button[@title='My Reports List:Go' and @rn='PopupQueryExecute']",
        'raw':          "xpath:='//button[@title='My Reports List:Go' and @rn='PopupQueryExecute']",
        'element_type': "button",
    },
    # button
    "btn_OrderSummaryCheckout": {
        'strategy':     "innertext",
        'value':        "Checkout",
        'raw':          "innertext:=Checkout",
        'element_type': "button",
    },
    # input
    "edit_MostRecentOrder": {
        'strategy':     "unknown",
        'value':        "html id := cd-scconrecentord",
        'raw':          "html id := cd-scconrecentord",
        'element_type': "input",
    },
    # table
    "tblSRodersContact": {
        'strategy':     "xpath",
        'value':        "//table[@id='SC-table-contact-search']",
        'raw':          "xpath:=//table[@id='SC-table-contact-search']",
        'element_type': "table",
    },
    # input
    "edit_SubChannel": {
        'strategy':     "html_id",
        'value':        " order360-sub-channel,value:=WEBSITE",
        'raw':          "html id:= order360-sub-channel,value:=WEBSITE",
        'element_type': "input",
    },
    # input
    "edit_Channel": {
        'strategy':     "xpath",
        'value':        "//input[@id='order360-channel']",
        'raw':          "xpath:=//input[@id='order360-channel']",
        'element_type': "input",
    },
    # link
    "lnk_SiteSalesOrders": {
        'strategy':     "xpath",
        'value':        "(//a[text()='Sales Orders'])[2]",
        'raw':          "xpath:=(//a[text()='Sales Orders'])[2]",
        'element_type': "link",
    },
    # link
    "lnk_SiteList": {
        'strategy':     "xpath",
        'value':        "(//a[text()='List'])[5]",
        'raw':          "xpath:=(//a[text()='List'])[5]",
        'element_type': "link",
    },
    # link
    "lnk_SiteMySalesOrders": {
        'strategy':     "xpath",
        'value':        "//a[@un='My Sales Orders']",
        'raw':          "xpath:=//a[@un='My Sales Orders']",
        'element_type': "link",
    },
    # element
    "lst_MySalesOrders": {
        'strategy':     "unknown",
        'value':        "all items:= My Team's Sales Orders;My Sales Orders;All Sales Orders",
        'raw':          "all items:= My Team's Sales Orders;My Sales Orders;All Sales Orders",
        'element_type': "element",
    },
    # link
    "lnk_PaymentDetailAdmin": {
        'strategy':     "xpath",
        'value':        "//a[text()='Payment Detail - Admin']",
        'raw':          "xpath:=//a[text()='Payment Detail - Admin']",
        'element_type': "link",
    },
    # input
    "Edit_MerchantAccount": {
        'strategy':     "acc_name",
        'value':        "Merchant Account",
        'raw':          "acc_name:=Merchant Account",
        'element_type': "input",
    },
    # input
    "Edit_PaymentProcessor": {
        'strategy':     "acc_name",
        'value':        "Payment Processor",
        'raw':          "acc_name:=Payment Processor",
        'element_type': "input",
    },
    # input
    "Edit_FraudScore": {
        'strategy':     "xpath",
        'value':        "(//input[@aria-label='Fraud Score'])[1]",
        'raw':          "xpath:=(//input[@aria-label='Fraud Score'])[1]",
        'element_type': "input",
    },
    # element
    "PG_BOL_PDF": {
        'strategy':     "xpath",
        'value':        "//h2[contains(text(),'Bill Of Lading PDF is available. Refresh main page to see document.')]",
        'raw':          "xpath:=//h2[contains(text(),'Bill Of Lading PDF is available. Refresh main page to see document.')]",
        'element_type': "element",
    },
    # element
    "PG_Manifest_PDF": {
        'strategy':     "xpath",
        'value':        "//h2[contains(text(),'Shipping Manifest PDF is available. Refresh main page to see document.')]",
        'raw':          "xpath:=//h2[contains(text(),'Shipping Manifest PDF is available. Refresh main page to see document.')]",
        'element_type': "element",
    },
    # button
    "btn_Refresh": {
        'strategy':     "xpath",
        'value':        "(//button/span[text()='Refresh'])[1]",
        'raw':          "xpath:=(//button/span[text()='Refresh'])[1]",
        'element_type': "button",
    },
    # button
    "btn_SignOutWebsite": {
        'strategy':     "xpath",
        'value':        "//button[text()='Sign Out' and contains(@class, 'link-button')]",
        'raw':          "xpath:=//button[text()='Sign Out' and contains(@class, 'link-button')]",
        'element_type': "button",
    },
    # button
    "btn_WebButtonProfile": {
        'strategy':     "xpath",
        'value':        "//button[@id='nav-dropdown-account-toggle']",
        'raw':          "xpath:=//button[@id='nav-dropdown-account-toggle']",
        'element_type': "button",
    },
    # element
    "wbElement_Reward": {
        'strategy':     "unknown",
        'value':        "html tag:= FORM",
        'raw':          "html tag:= FORM",
        'element_type': "element",
    },
    # button
    "btn_ApplyRewards": {
        'strategy':     "xpath",
        'value':        "(//button[@type='submit'][normalize-space()='Apply'])[1]",
        'raw':          "xpath:=(//button[@type='submit'][normalize-space()='Apply'])[1]",
        'element_type': "button",
    },
    # button
    "btn_ApplyRewards2": {
        'strategy':     "xpath",
        'value':        "//FORM[2]/BUTTON[1]",
        'raw':          "xpath:=//FORM[2]/BUTTON[1]",
        'element_type': "button",
    },
    # element
    "edt_PasswordSign": {
        'strategy':     "unknown",
        'value':        "html tag:=INPUT,name:=password,type:=password",
        'raw':          "html tag:=INPUT,name:=password,type:=password",
        'element_type': "element",
    },
    # element
    "edt_SNEmail": {
        'strategy':     "unknown",
        'value':        "html tag:=INPUT,name:=email,type:=text",
        'raw':          "html tag:=INPUT,name:=email,type:=text",
        'element_type': "element",
    },
    # button
    "btn_SignInWebOrder": {
        'strategy':     "xpath",
        'value':        "//MAIN[@id='main']/DIV[2]/FORM[1]/BUTTON[1]",
        'raw':          "xpath:=//MAIN[@id='main']/DIV[2]/FORM[1]/BUTTON[1]",
        'element_type': "button",
    },
    # button
    "WebButton_SearchwebProduct": {
        'strategy':     "xpath",
        'value':        " (//*[name()='svg' and @data-icon='nav_search'])[2]",
        'raw':          "xpath:= (//*[name()='svg' and @data-icon='nav_search'])[2]",
        'element_type': "button",
    },
    # element
    "webElement_SleepNumberRewards": {
        'strategy':     "unknown",
        'value':        "html tag:=SPAN,innertext:=Sleep Number Rewards Member",
        'raw':          "html tag:=SPAN,innertext:=Sleep Number Rewards Member",
        'element_type': "element",
    },
    # link
    "link_SleepNumberRewards": {
        'strategy':     "unknown",
        'value':        "html tag:=A,innertext:=Sleep Number Rewards",
        'raw':          "html tag:=A,innertext:=Sleep Number Rewards",
        'element_type': "link",
    },
    # element
    "webEdit_CustomerCategory": {
        'strategy':     "html_id",
        'value':        "cd-Customer-Category,html tag:=INPUT,value:=Smart Sleeper",
        'raw':          "html id:=cd-Customer-Category,html tag:=INPUT,value:=Smart Sleeper",
        'element_type': "element",
    },
    # button
    "WebBtn_AddToCart": {
        'strategy':     "innertext",
        'value':        "Add to cart, xpath :=//button[@data-qa='add-to-cart-btn-bedding-sticky-bar']",
        'raw':          "innertext:=Add to cart, xpath :=//button[@data-qa='add-to-cart-btn-bedding-sticky-bar']",
        'element_type': "button",
    },
    # button
    "WebBtn_SecureCheckOut": {
        'strategy':     "html_id",
        'value':        "main-checkout-button",
        'raw':          "html id:=main-checkout-button",
        'element_type': "button",
    },
    # element
    "Weblink_signupBtn": {
        'strategy':     "innertext",
        'value':        "Sign Up",
        'raw':          "innertext:=Sign Up",
        'element_type': "element",
    },
    # element
    "WebRadioGrp_StoneBtn": {
        'strategy':     "xpath",
        'value':        "//img[@alt='Stone' and contains(@class,'w-8')]",
        'raw':          "Xpath:=//img[@alt='Stone' and contains(@class,'w-8')]",
        'element_type': "element",
    },
    # element
    "WebElement_AppointDate": {
        'strategy':     "xpath",
        'value':        " //section[contains(@class,'delivery-date-section')]//h2[normalize-space()='Appointment Date']/following-sibling::p[1]",
        'raw':          "xpath:= //section[contains(@class,'delivery-date-section')]//h2[normalize-space()='Appointment Date']/following-sibling::p[1]",
        'element_type': "element",
    },
    # element
    "WebElement_Calender": {
        'strategy':     "xpath",
        'value':        " //div[contains(@class,'react-calendar__month-view__days')]",
        'raw':          "xpath:= //div[contains(@class,'react-calendar__month-view__days')]",
        'element_type': "element",
    },
    # button
    "WebBtn_AppointmtConfirm": {
        'strategy':     "innertext",
        'value':        "Confirm my delivery",
        'raw':          "innertext:=Confirm my delivery",
        'element_type': "button",
    },
    # link
    "WebLink_ScheduleDelvry": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Schedule your delivery",
        'raw':          "innerhtml:=Schedule your delivery",
        'element_type': "link",
    },
    # button
    "WebBtn_WebAdvClose": {
        'strategy':     "unknown",
        'value':        "xpath :=//button[@type='button' and @aria-label='Close' and @data-dismiss='modal']",
        'raw':          "xpath :=//button[@type='button' and @aria-label='Close' and @data-dismiss='modal']",
        'element_type': "button",
    },
    # link
    "lnk_ShipToDetails": {
        'strategy':     "xpath",
        'value':        "//a[text()='Ship To Details']",
        'raw':          "xpath:=//a[text()='Ship To Details']",
        'element_type': "link",
    },
    # input
    "Edit_AddressLine1": {
        'strategy':     "acc_name",
        'value':        "Address Line 1",
        'raw':          "acc_name:=Address Line 1",
        'element_type': "input",
    },
    # element
    "Win_regexpwndclass": {
        'strategy':     "unknown",
        'value':        "regexpwndclass:=CASCADIA_HOSTING_WINDOW_CLASS",
        'raw':          "regexpwndclass:=CASCADIA_HOSTING_WINDOW_CLASS",
        'element_type': "element",
    },
    # button
    "btn_AccountLookup": {
        'strategy':     "unknown",
        'value':        "html tag:=BUTTON,innertext:=Account LookUp",
        'raw':          "html tag:=BUTTON,innertext:=Account LookUp",
        'element_type': "button",
    },
    # element
    "wbElement_SynchronyAccountLookup": {
        'strategy':     "unknown",
        'value':        "class:=name no-margin,html tag:=P,innertext:=Synchrony Account Lookup",
        'raw':          "class:=name no-margin,html tag:=P,innertext:=Synchrony Account Lookup",
        'element_type': "element",
    },
    # element
    "webEdit_SynchronyAccountLookupPhoneNo": {
        'strategy':     "unknown",
        'value':        "html tag:=INPUT,name:=finphoneNumber",
        'raw':          "html tag:=INPUT,name:=finphoneNumber",
        'element_type': "element",
    },
    # button
    "btn_SynchronyAccountLookupSubmit": {
        'strategy':     "html_id",
        'value':        "SC-FinLookup-Submit,html tag:=BUTTON,innertext:=Submit",
        'raw':          "html id:=SC-FinLookup-Submit,html tag:=BUTTON,innertext:=Submit",
        'element_type': "button",
    },
    # element
    "wbElement_SynchronyAccountLookupErroMsg": {
        'strategy':     "unknown",
        'value':        "class:=modal-content less-height,html tag:=DIV,innertext:=Synchrony Private Label Account has been closed. Please either apply for a new Sleep Number Synchrony account or contact Synchrony for any concerns. ok ",
        'raw':          "class:=modal-content less-height,html tag:=DIV,innertext:=Synchrony Private Label Account has been closed. Please either apply for a new Sleep Number Synchrony account or contact Synchrony for any concerns. ok ",
        'element_type': "element",
    },
    # element
    "lst_LookupMethod": {
        'strategy':     "html_id",
        'value':        "fin-lookupMethod",
        'raw':          "html id:=fin-lookupMethod",
        'element_type': "element",
    },
    # element
    "webEdit_AccountLookupFirstName": {
        'strategy':     "html_id",
        'value':        "fin-firstName,html tag:=INPUT,name:=finfirstName",
        'raw':          "html id:=fin-firstName,html tag:=INPUT,name:=finfirstName",
        'element_type': "element",
    },
    # element
    "webEdit_AccountLookupLastName": {
        'strategy':     "html_id",
        'value':        "fin-lastName,html tag:=INPUT,name:=finlastName",
        'raw':          "html id:=fin-lastName,html tag:=INPUT,name:=finlastName",
        'element_type': "element",
    },
    # element
    "webEdit_AccountLookupZipCode": {
        'strategy':     "html_id",
        'value':        "fin-zipCode,html tag:=INPUT,name:=finzipCode",
        'raw':          "html id:=fin-zipCode,html tag:=INPUT,name:=finzipCode",
        'element_type': "element",
    },
    # element
    "webEdit_AccountLookupLastDigitSSN": {
        'strategy':     "html_id",
        'value':        "fin-ssn4,html tag:=INPUT,name:=finssn4",
        'raw':          "html id:=fin-ssn4,html tag:=INPUT,name:=finssn4",
        'element_type': "element",
    },
    # button
    "btn_AccountLookupOK": {
        'strategy':     "unknown",
        'value':        "html tag:=BUTTON,innertext:=ok",
        'raw':          "html tag:=BUTTON,innertext:=ok",
        'element_type': "button",
    },
    # element
    "WebElement_AccountLkupFN_RequiredMsg": {
        'strategy':     "xpath",
        'value':        "//div[text()='First name is required.']",
        'raw':          "Xpath:=//div[text()='First name is required.']",
        'element_type': "element",
    },
    # element
    "WebElement_AccountLkupLN_RequiredMsg": {
        'strategy':     "xpath",
        'value':        "//div[text()='Last name is required.']",
        'raw':          "Xpath:=//div[text()='Last name is required.']",
        'element_type': "element",
    },
    # element
    "WebElement_AccountLkupZipCode_RequiredMsg": {
        'strategy':     "xpath",
        'value':        "//div[text()='Zip code is required.']",
        'raw':          "Xpath:=//div[text()='Zip code is required.']",
        'element_type': "element",
    },
    # element
    "WebElement_AccountLkupLastDigitSSN_RequiredMsg": {
        'strategy':     "xpath",
        'value':        "//div[text()='SSN last 4 digits are required.']",
        'raw':          "Xpath:=//div[text()='SSN last 4 digits are required.']",
        'element_type': "element",
    },
    # element
    "WebElement_AccntLkupNoAccntFound": {
        'strategy':     "html_id",
        'value':        "AccLookupResponse",
        'raw':          "html id:=AccLookupResponse",
        'element_type': "element",
    },
    # button
    "WebButton_AccntLookupNoAccntFound": {
        'strategy':     "xpath",
        'value':        " //button[@id='SC-SYNAccLookup-NotFound-ok']",
        'raw':          "Xpath:= //button[@id='SC-SYNAccLookup-NotFound-ok']",
        'element_type': "button",
    },
    # button
    "WebButton_AccntLookupSyncPageClose": {
        'strategy':     "xpath",
        'value':        " //div[@id='SC-AccoutLookup-popup']//button[text()='Close' and @id='sc-fin-lookup-close']",
        'raw':          "Xpath:= //div[@id='SC-AccoutLookup-popup']//button[text()='Close' and @id='sc-fin-lookup-close']",
        'element_type': "button",
    },
    # button
    "WebButton_AccntLookupSyncPageCancel": {
        'strategy':     "xpath",
        'value':        " //button[@id='SC-FinLookup-Cancel']",
        'raw':          "Xpath:= //button[@id='SC-FinLookup-Cancel']",
        'element_type': "button",
    },
    # element
    "AccountLookup_FirstNMLabel": {
        'strategy':     "innertext",
        'value':        "First Name, xpath :=//label[@for='firstName' and @class='SC-label']",
        'raw':          "innertext:=First Name, xpath :=//label[@for='firstName' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_LastNMLabel": {
        'strategy':     "xpath",
        'value':        "//label[@for='lastName' and @class='SC-label']",
        'raw':          "xpath:=//label[@for='lastName' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_AccountNumberLabel": {
        'strategy':     "xpath",
        'value':        "//label[@for='AccNumber' and @class='SC-label']",
        'raw':          "xpath:=//label[@for='AccNumber' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_AvailableLimitLabel": {
        'strategy':     "xpath",
        'value':        "//label[contains(text(),'Available Credit Limit')]",
        'raw':          "xpath:=//label[contains(text(),'Available Credit Limit')]",
        'element_type': "element",
    },
    # element
    "AccountLookup_AccountStatusLabel": {
        'strategy':     "innertext",
        'value':        "Account Status, xpath:=//label[@for='status' and @class='SC-label']",
        'raw':          "innertext:=Account Status, xpath:=//label[@for='status' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_ExpiryDateLabel": {
        'strategy':     "xpath",
        'value':        "//label[contains(text(),'Expiry Date')]",
        'raw':          "xpath:=//label[contains(text(),'Expiry Date')]",
        'element_type': "element",
    },
    # element
    "AccountLookup_AddressLineLabel": {
        'strategy':     "innertext",
        'value':        "Address Line 1, xpath:=//label[@for='addrline1' and @class='SC-label']",
        'raw':          "innertext:=Address Line 1, xpath:=//label[@for='addrline1' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_CityLabel": {
        'strategy':     "innertext",
        'value':        "City, xpath:=//label[@for='city' and @class='SC-label']",
        'raw':          "innertext:=City, xpath:=//label[@for='city' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_StateLabel": {
        'strategy':     "innertext",
        'value':        "State, xpath:=//label[@for='state' and @class='SC-label']",
        'raw':          "innertext:=State, xpath:=//label[@for='state' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_ZipCodeLabel": {
        'strategy':     "innertext",
        'value':        "ZipCode, xpath:=//label[@for='zipcode' and @class='SC-label']",
        'raw':          "innertext:=ZipCode, xpath:=//label[@for='zipcode' and @class='SC-label']",
        'element_type': "element",
    },
    # element
    "AccountLookup_PhoneNumberLabel": {
        'strategy':     "innertext",
        'value':        "Phone Number, xpath:=//label[@for='phn' and @class='SC-label']",
        'raw':          "innertext:=Phone Number, xpath:=//label[@for='phn' and @class='SC-label']",
        'element_type': "element",
    },
    # input
    "WebEdit_AccntLkupPhneNumber": {
        'strategy':     "xpath",
        'value':        "//input[@id='fin-phoneNumber' and @name='finphoneNumber'and @class='SC-input valid']",
        'raw':          "xpath:=//input[@id='fin-phoneNumber' and @name='finphoneNumber'and @class='SC-input valid']",
        'element_type': "input",
    },
    # element
    "BrowserBringg": {
        'strategy':     "name",
        'value':        "Bringg.*",
        'raw':          "name:=Bringg.*",
        'element_type': "element",
    },
    # page
    "PageBringg": {
        'strategy':     "unknown",
        'value':        "title:=Bringg.*",
        'raw':          "title:=Bringg.*",
        'element_type': "page",
    },
    # element
    "WebElementPlanning": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Planning",
        'raw':          "innerhtml:=Planning",
        'element_type': "element",
    },
    # element
    "WebElementOrderID": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Order ID: <strong>All</strong>.*",
        'raw':          "innerhtml:=Order ID: <strong>All</strong>.*",
        'element_type': "element",
    },
    # element
    "WebElementOrderValue": {
        'strategy':     "innertext",
        'value':        "Order ID",
        'raw':          "innertext:=Order ID",
        'element_type': "element",
    },
    # button
    "WebButton_Optimize": {
        'strategy':     "name",
        'value':        "Optimize",
        'raw':          "name:=Optimize",
        'element_type': "button",
    },
    # button
    "WebButton_OptimizeOrder": {
        'strategy':     "unknown",
        'value':        "innerhtml:=<span>Optimize 1 order</span>",
        'raw':          "innerhtml:=<span>Optimize 1 order</span>",
        'element_type': "button",
    },
    # button
    "WebButton_CreateRoutes": {
        'strategy':     "unknown",
        'value':        "innerhtml:=<span>Create routes</span>",
        'raw':          "innerhtml:=<span>Create routes</span>",
        'element_type': "button",
    },
    # button
    "WebButton_Done": {
        'strategy':     "xpath",
        'value':        "//span[text()='Done']",
        'raw':          "xpath:=//span[text()='Done']",
        'element_type': "button",
    },
    # input
    "WebEdit_OrderSearch": {
        'strategy':     "xpath",
        'value':        "(//span[text()='Order ID'])[2]",
        'raw':          "xpath:=(//span[text()='Order ID'])[2]",
        'element_type': "input",
    },
    # element
    "WebElement_OrderSearch": {
        'strategy':     "xpath",
        'value':        "(//h5[text()='Order ID'])",
        'raw':          "xpath:=(//h5[text()='Order ID'])",
        'element_type': "element",
    },
    # button
    "WebButton_Actions": {
        'strategy':     "unknown",
        'value':        "class:=ant-btn ant-btn-primary bringg-btn, name:=Actions, data-test-id=order-actions",
        'raw':          "class:=ant-btn ant-btn-primary bringg-btn, name:=Actions, data-test-id=order-actions",
        'element_type': "button",
    },
    # button
    "WebButton_BundlePromoClose": {
        'strategy':     "xpath",
        'value':        "//*[@title='Order Line Item Waterfall List:Close']",
        'raw':          "xpath:=//*[@title='Order Line Item Waterfall List:Close']",
        'element_type': "button",
    },
    # element
    "WebTable_BundlePromo": {
        'strategy':     "xpath",
        'value':        "//table[@summary='Order Line Item Waterfall']",
        'raw':          "xpath:=//table[@summary='Order Line Item Waterfall']",
        'element_type': "element",
    },
    # element
    "WebElement_LineDetails_NetPrice": {
        'strategy':     "xpath",
        'value':        "//div[@class='delete-title']/../following-sibling::div//p[@class='item-value link-bg SC-order-line']",
        'raw':          "xpath:=//div[@class='delete-title']/../following-sibling::div//p[@class='item-value link-bg SC-order-line']",
        'element_type': "element",
    },
    # element
    "WebTable_AuditTrail_ColsCount": {
        'strategy':     "xpath",
        'value':        "//table[@aria-labelledby='gbox_s_1_l']",
        'raw':          "xpath:=//table[@aria-labelledby='gbox_s_1_l']",
        'element_type': "element",
    },
    # element
    "WebTable_AuditTrail_FullTable": {
        'strategy':     "xpath",
        'value':        "//*[@id='s_1_l']",
        'raw':          "xpath:=//*[@id='s_1_l']",
        'element_type': "element",
    },
    # element
    "WebTabStrip_HDSR": {
        'strategy':     "unknown",
        'value':        "all items:=Notes;Notes;Activities;Activities;Order Lines;Order Lines;Customer Reviews;Audit Trail",
        'raw':          "all items:=Notes;Notes;Activities;Activities;Order Lines;Order Lines;Customer Reviews;Audit Trail",
        'element_type': "element",
    },
    # button
    "WebBtn_DownArrow": {
        'strategy':     "unknown",
        'value':        "html id :=j_s_sctrl_tabScreen",
        'raw':          "html id :=j_s_sctrl_tabScreen",
        'element_type': "button",
    },
    # element
    "WebTabStrip_HomeTab": {
        'strategy':     "unknown",
        'value':        "all items:=Home;Accounts;Contacts;Administration - Product;Activities;Quotes;Sales Orders;Service;Calendar;Field Service;Service Region;Scheduler Administration;RMA Label History;Digital Product Assets; Assets;Service Orders;Administration - Rules",
        'raw':          "all items:=Home;Accounts;Contacts;Administration - Product;Activities;Quotes;Sales Orders;Service;Calendar;Field Service;Service Region;Scheduler Administration;RMA Label History;Digital Product Assets; Assets;Service Orders;Administration - Rules",
        'element_type': "element",
    },
    # input
    "WebEdit_ShipToAdres": {
        'strategy':     "xpath",
        'value':        "(//input[@type='text' and @aria-label='Starting with'])[3]",
        'raw':          "xpath:=(//input[@type='text' and @aria-label='Starting with'])[3]",
        'element_type': "input",
    },
    # button
    "WebBtn_CalculateHD": {
        'strategy':     "innertext",
        'value':        "Calculate HD Price, acc_name:=Contact Addresses List:Calculate HD Price",
        'raw':          "innertext:=Calculate HD Price, acc_name:=Contact Addresses List:Calculate HD Price",
        'element_type': "button",
    },
    # element
    "WebBtnOK_ContactAdd": {
        'strategy':     "acc_name",
        'value':        " Contact Addresses List:OK,innerhtml:=<span>OK</span>",
        'raw':          "acc_name:= Contact Addresses List:OK,innerhtml:=<span>OK</span>",
        'element_type': "element",
    },
    # element
    "WebElement_DiscountDetails": {
        'strategy':     "innertext",
        'value':        "Discount Details",
        'raw':          "innertext:=Discount Details",
        'element_type': "element",
    },
    # button
    "WebButton_DiscontDetailGo": {
        'strategy':     "xpath",
        'value':        " //button[@id='s_1_1_16_0_Ctrl']",
        'raw':          "xpath:= //button[@id='s_1_1_16_0_Ctrl']",
        'element_type': "button",
    },
    # button
    "WebButton_LineDetails": {
        'strategy':     "xpath",
        'value':        "//button[@id='prod-expand-collapse']",
        'raw':          "xpath:=//button[@id='prod-expand-collapse']",
        'element_type': "button",
    },
    # button
    "WebButton_ClickEdit": {
        'strategy':     "xpath",
        'value':        "//*[@id='SCDiscountsedit_1-2BM0H9G3']",
        'raw':          "xpath:=//*[@id='SCDiscountsedit_1-2BM0H9G3']",
        'element_type': "button",
    },
    # element
    "WebElement_ClickProductCoupon": {
        'strategy':     "html_id",
        'value':        "Productcouponlabel",
        'raw':          "html id:=Productcouponlabel",
        'element_type': "element",
    },
    # button
    "WebButton_pickpromoSearch": {
        'strategy':     "acc_name",
        'value':        "Pick Promotion List:Query",
        'raw':          "acc_name:=Pick Promotion List:Query",
        'element_type': "button",
    },
    # button
    "WebButton_PromoGo": {
        'strategy':     "acc_name",
        'value':        "Pick Promotion List:Go",
        'raw':          "acc_name:=Pick Promotion List:Go",
        'element_type': "button",
    },
    # input
    "WebEdit_CoupanCode": {
        'strategy':     "unknown",
        'value':        "html id := SC-line-Coupon-value",
        'raw':          "html id := SC-line-Coupon-value",
        'element_type': "input",
    },
    # button
    "WebButton_PromotionGo": {
        'strategy':     "xpath",
        'value':        "//*[@id='s_15_1_15_0_Ctrl']",
        'raw':          "xpath:=//*[@id='s_15_1_15_0_Ctrl']",
        'element_type': "button",
    },
    # button
    "WebButton_DiscountOk": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-Ok-Discount']",
        'raw':          "xpath:=//*[@id='SC-Ok-Discount']",
        'element_type': "button",
    },
    # button
    "WebButton_ApplyCoupon": {
        'strategy':     "html_id",
        'value':        "sc-line-cp-apply",
        'raw':          "html id:=sc-line-cp-apply",
        'element_type': "button",
    },
    # element
    "WebElement_NetPrice": {
        'strategy':     "unknown",
        'value':        "class:=item-value link-bg SC-order-line",
        'raw':          "class:=item-value link-bg SC-order-line",
        'element_type': "element",
    },
    # button
    "WebButton_CancelButton": {
        'strategy':     "xpath",
        'value':        "/html/body/div[1]/div/div[6]/div/div[8]/div/div[1]/div/div[1]/div[2]/div[1]/div[2]/div/div[2]/div/div[2]/div/div[2]/div[1]/div[1]/div/img",
        'raw':          "Xpath:=/html/body/div[1]/div/div[6]/div/div[8]/div/div[1]/div/div[1]/div[2]/div[1]/div[2]/div/div[2]/div/div[2]/div/div[2]/div[1]/div[1]/div/img",
        'element_type': "button",
    },
    # element
    "WebElementNetPriceValue": {
        'strategy':     "xpath",
        'value':        "/html/body/div[1]/div/div[6]/div/div[8]/div/div[1]/div/div[1]/div[2]/div[1]/div[2]/div/div[2]/div/div[2]/div/div[2]/div[1]/div[2]/div[6]/p[2]",
        'raw':          "Xpath:=/html/body/div[1]/div/div[6]/div/div[8]/div/div[1]/div/div[1]/div[2]/div[1]/div[2]/div/div[2]/div/div[2]/div/div[2]/div[1]/div[2]/div[6]/p[2]",
        'element_type': "element",
    },
    # element
    "WebNote_Link": {
        'strategy':     "innertext",
        'value':        "Notes",
        'raw':          "innertext:=Notes",
        'element_type': "element",
    },
    # element
    "WebActivites_Link": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Activities",
        'raw':          "innerhtml:=Activities",
        'element_type': "element",
    },
    # element
    "WebPlanning_Link": {
        'strategy':     "unknown",
        'value':        "outertext:=Planning",
        'raw':          "outertext:=Planning",
        'element_type': "element",
    },
    # element
    "WebElement_CheckBox": {
        'strategy':     "unknown",
        'value':        "class:=ant-select-selector",
        'raw':          "class:=ant-select-selector",
        'element_type': "element",
    },
    # input
    "WebEdit_Market": {
        'strategy':     "xpath",
        'value':        "//div[@data-test-id='monitoring-teams-selector']",
        'raw':          "Xpath:=//div[@data-test-id='monitoring-teams-selector']",
        'element_type': "input",
    },
    # element
    "WebElement_ClearBox": {
        'strategy':     "xpath",
        'value':        "//span[contains(@class,'ant-select-clear')]",
        'raw':          "Xpath:=//span[contains(@class,'ant-select-clear')]",
        'element_type': "element",
    },
    # input
    "WebEdit_MarketType": {
        'strategy':     "acc_name",
        'value':        "Group",
        'raw':          "acc_name:=Group",
        'element_type': "input",
    },
    # button
    "WebButton_MarkPlanned": {
        'strategy':     "xpath",
        'value':        "//a[@data-test-id='link' and contains(@href,'#/runs/')]",
        'raw':          "Xpath:=//a[@data-test-id='link' and contains(@href,'#/runs/')]",
        'element_type': "button",
    },
    # link
    "WebLink_SRnumber": {
        'strategy':     "xpath",
        'value':        "//*[@id='1_s_1_l_SR_Number']/a",
        'raw':          "Xpath:=//*[@id='1_s_1_l_SR_Number']/a",
        'element_type': "link",
    },
    # element
    "WebElement_ViewContact": {
        'strategy':     "xpath",
        'value':        "//*[@id='gotoContact']",
        'raw':          "Xpath:=//*[@id='gotoContact']",
        'element_type': "element",
    },
    # element
    "Webelement_AccountLookupBox": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-AccoutLookup-popup']/div/div",
        'raw':          "Xpath:=//*[@id='SC-AccoutLookup-popup']/div/div",
        'element_type': "element",
    },
    # element
    "Webelement_FinanaceAccount": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-AccoutLookup-popup']/div/div/div[1]/div/div[2]",
        'raw':          "Xpath:=//*[@id='SC-AccoutLookup-popup']/div/div/div[1]/div/div[2]",
        'element_type': "element",
    },
    # button
    "WebBtn_CloseACCFortva": {
        'strategy':     "xpath",
        'value':        " //div[contains(@class,'modal-content')] [.//p[normalize-space()='Accept Fortiva Offer']]  //button[@type='button' and @data-dismiss='modal' and contains(@class,'SC-close-popup')]",
        'raw':          "xpath:= //div[contains(@class,'modal-content')] [.//p[normalize-space()='Accept Fortiva Offer']]  //button[@type='button' and @data-dismiss='modal' and contains(@class,'SC-close-popup')]",
        'element_type': "button",
    },
    # element
    "Webelemnt_AcclookupBox": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-AccoutLookup-Response']/div/div",
        'raw':          "xpath:=//*[@id='SC-AccoutLookup-Response']/div/div",
        'element_type': "element",
    },
    # button
    "WebButton_AcclookupAccept": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-FinLookup-Accept']",
        'raw':          "xpath:=//*[@id='SC-FinLookup-Accept']",
        'element_type': "button",
    },
    # input
    "WebEdit_AccNumberField": {
        'strategy':     "xpath",
        'value':        "//*[@id='financeaccountnumber']",
        'raw':          "xpath:=//*[@id='financeaccountnumber']",
        'element_type': "input",
    },
    # element
    "Webbtn_AcclookupReject": {
        'strategy':     "html_id",
        'value':        "SC-FinLookup-Reject",
        'raw':          "html id:=SC-FinLookup-Reject",
        'element_type': "element",
    },
    # element
    "WebList_Lookup_Method": {
        'strategy':     "unknown",
        'value':        "class:=select-box con-select-box margin-top valid",
        'raw':          "class:=select-box con-select-box margin-top valid",
        'element_type': "element",
    },
    # image
    "WebImage_CancelAppFortiva": {
        'strategy':     "html_id",
        'value':        "SC-cancel-finance, file name:=icon-cancel\\.png, class:=cancel-finance",
        'raw':          "html id:=SC-cancel-finance, file name:=icon-cancel\\.png, class:=cancel-finance",
        'element_type': "image",
    },
    # element
    "Webelemnt_PaymentDue": {
        'strategy':     "xpath",
        'value':        "//*[@id='SC-payment-details']/div[1]/div/div[3]/p",
        'raw':          "Xpath:=//*[@id='SC-payment-details']/div[1]/div/div[3]/p",
        'element_type': "element",
    },
    # element
    "WebElem_TotalOrdSales": {
        'strategy':     "html_id",
        'value':        "oder360total",
        'raw':          "html id:=oder360total",
        'element_type': "element",
    },
    # element
    "WebElment_FirstName": {
        'strategy':     "xpath",
        'value':        "//input[@id='SC_FirstName']",
        'raw':          "Xpath:=//input[@id='SC_FirstName']",
        'element_type': "element",
    },
    # element
    "Webelemnt_ReqCreditAmt": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Requested Credit Amount",
        'raw':          "innerhtml:=Requested Credit Amount",
        'element_type': "element",
    },
    # element
    "Webelement_LastName": {
        'strategy':     "xpath",
        'value':        "//input[@id='SC_LastName']",
        'raw':          "Xpath:=//input[@id='SC_LastName']",
        'element_type': "element",
    },
    # element
    "Webelment_EmailID": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Email Address provided is invalid",
        'raw':          "innerhtml:=Email Address provided is invalid",
        'element_type': "element",
    },
    # input
    "WebEdit_DueAmount": {
        'strategy':     "html_id",
        'value':        "cashPaymentDue, class:=input-box big icon-pading",
        'raw':          "html id:=cashPaymentDue, class:=input-box big icon-pading",
        'element_type': "input",
    },
    # button
    "WebBtn_AddCoApplicant": {
        'strategy':     "html_id",
        'value':        "sc_goto_addcoapp",
        'raw':          "html id:=sc_goto_addcoapp",
        'element_type': "button",
    },
    # element
    "WebElment_PrimaryApplicant": {
        'strategy':     "html_id",
        'value':        "co-checkbox",
        'raw':          "html id:=co-checkbox",
        'element_type': "element",
    },
    # input
    "WebEdit_CoApplicantFstName": {
        'strategy':     "html_id",
        'value':        "Co_FirstName",
        'raw':          "html id:=Co_FirstName",
        'element_type': "input",
    },
    # input
    "WebEdit_CoApplicantlastName": {
        'strategy':     "html_id",
        'value':        "Co_LastName",
        'raw':          "html id:=Co_LastName",
        'element_type': "input",
    },
    # element
    "WebList_CoApplicantPhnNumberType": {
        'strategy':     "html_id",
        'value':        "Co_Phonenumtype",
        'raw':          "html id:=Co_Phonenumtype",
        'element_type': "element",
    },
    # element
    "Webedit_CoApplicantPHnNumber": {
        'strategy':     "html_id",
        'value':        "Co_SecondaryPhn",
        'raw':          "html id:=Co_SecondaryPhn",
        'element_type': "element",
    },
    # element
    "Weblist_CoApplicantResiditialStatus": {
        'strategy':     "html_id",
        'value':        "Co_Residental_Status",
        'raw':          "html id:=Co_Residental_Status",
        'element_type': "element",
    },
    # input
    "WebEdit_CoApplicantMonthlyNetIncome": {
        'strategy':     "html_id",
        'value':        "Co_MNI",
        'raw':          "html id:=Co_MNI",
        'element_type': "input",
    },
    # input
    "WebEdit_CoApplicantDOB": {
        'strategy':     "html_id",
        'value':        "Co_DOB",
        'raw':          "html id:=Co_DOB",
        'element_type': "input",
    },
    # input
    "WebEdit_CoapplicantSSnNumber": {
        'strategy':     "html_id",
        'value':        "Co_SSN",
        'raw':          "html id:=Co_SSN",
        'element_type': "input",
    },
    # button
    "WebBtn_CoApplicantNxtBtn": {
        'strategy':     "html_id",
        'value':        "SC-coapplicant-next",
        'raw':          "html id:=SC-coapplicant-next",
        'element_type': "button",
    },
    # element
    "WebElement_CoFirstname": {
        'strategy':     "xpath",
        'value':        "//*[@id='Co_FirstName']",
        'raw':          "Xpath:=//*[@id='Co_FirstName']",
        'element_type': "element",
    },
    # element
    "WebElement_CoLastName": {
        'strategy':     "xpath",
        'value':        "//*[@id='Co_LastName']",
        'raw':          "Xpath:=//*[@id='Co_LastName']",
        'element_type': "element",
    },
    # element
    "WebElement_CoSSnNumber": {
        'strategy':     "xpath",
        'value':        "//*[@id='Co_SSN']",
        'raw':          "Xpath:=//*[@id='Co_SSN']",
        'element_type': "element",
    },
    # element
    "WebElement_CoMonthlyNetIncome": {
        'strategy':     "xpath",
        'value':        "//*[@id='Co_MNI']",
        'raw':          "Xpath:=//*[@id='Co_MNI']",
        'element_type': "element",
    },
    # element
    "WebElement_RemoveCoApplicant": {
        'strategy':     "innertext",
        'value':        " Remove Co-Applicant, html id:=remvoe-co-applicant",
        'raw':          "innertext:= Remove Co-Applicant, html id:=remvoe-co-applicant",
        'element_type': "element",
    },
    # element
    "WebElement_CoApplicantBtn": {
        'strategy':     "xpath",
        'value':        "//*[@id='sc-aff-co-app']/p",
        'raw':          "Xpath:=//*[@id='sc-aff-co-app']/p",
        'element_type': "element",
    },
    # button
    "WebBtn_ApplicantNxtBtn": {
        'strategy':     "html_id",
        'value':        "sc_goto_gotoreview",
        'raw':          "html id:=sc_goto_gotoreview",
        'element_type': "button",
    },
    # button
    "WebBtn_RemoveCoApplicant": {
        'strategy':     "html_id",
        'value':        "remvoe-co-applicant",
        'raw':          "html id:=remvoe-co-applicant",
        'element_type': "button",
    },
    # element
    "WebElemnet_ApplicantTab": {
        'strategy':     "xpath",
        'value':        "//*[@id='sc-fcc-primary-applicant']",
        'raw':          "Xpath:=//*[@id='sc-fcc-primary-applicant']",
        'element_type': "element",
    },
    # link
    "WebLink_ProdPromotionsBtn": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Product Promotions",
        'raw':          "innerhtml:=Product Promotions",
        'element_type': "link",
    },
    # button
    "WebBtn_PromotionQueryBtn": {
        'strategy':     "acc_name",
        'value':        "Product Promotions List:Query",
        'raw':          "acc_name:=Product Promotions List:Query",
        'element_type': "button",
    },
    # input
    "WebEdit_PromotionsName": {
        'strategy':     "xpath",
        'value':        "//input[@role='textbox' and @name='Name']",
        'raw':          "Xpath:=//input[@role='textbox' and @name='Name']",
        'element_type': "input",
    },
    # button
    "WebBtn_PromotionsListGoBtn": {
        'strategy':     "xpath",
        'value':        "//button[@rn='ExecuteQuery' and @aria-label='Product Promotions List:Go']",
        'raw':          "Xpath:=//button[@rn='ExecuteQuery' and @aria-label='Product Promotions List:Go']",
        'element_type': "button",
    },
    # element
    "WebElement_PromotionDollar": {
        'strategy':     "xpath",
        'value':        "//div[text()='Dollar Cap Amount']",
        'raw':          "xpath:=//div[text()='Dollar Cap Amount']",
        'element_type': "element",
    },
    # link
    "WebLink_EligibilityRulesBtn": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Eligibility and Compatibility Rules",
        'raw':          "innerhtml:=Eligibility and Compatibility Rules",
        'element_type': "link",
    },
    # element
    "WebElement_DollarAmountBtn": {
        'strategy':     "unknown",
        'value':        "innerhtml:=Dollar Cap Amount",
        'raw':          "innerhtml:=Dollar Cap Amount",
        'element_type': "element",
    },
    # element
    "webEdit_DollarCapField": {
        'strategy':     "xpath",
        'value':        "//input[@aria-label='Dollar Cap Amount']",
        'raw':          "xpath:=//input[@aria-label='Dollar Cap Amount']",
        'element_type': "element",
    },
    # element
    "Webedit_DollarCapAmountField": {
        'strategy':     "xpath",
        'value':        "//input[@rn='SC Dollar Cap Amount']",
        'raw':          "xpath:=//input[@rn='SC Dollar Cap Amount']",
        'element_type': "element",
    },
}


def get_locator(var_name: str) -> dict | None:
    """Look up a Siebel locator by its UFT variable name."""
    return SIEBEL_LOCATORS.get(var_name)