from filter import create_filters
from dashboard import (
    create_dashboard,
    set_dashboard_layout,
    add_pie_chart_gadget_and_configure,
    add_two_dim_stats_gadget_and_configure,
    add_filter_results_gadget_and_configure
)
from datetime import datetime


if __name__ == "__main__":
    filters = create_filters()
    print("Created Filters:")
    print(filters)

    # Use current week and year
    now = datetime.now()
    current_week = now.isocalendar()[1]
    current_year = now.year

    # Dashboard 1: Iravath_Week_{current_week}_{current_year}_Summary
    dash_name_1 = f"Iravath_Week_{current_week:02d}_{current_year}_Summary"
    print(f"Creating dashboard: {dash_name_1}")
    dashboard_id_1 = create_dashboard(dash_name_1)
    set_dashboard_layout(dashboard_id_1, "A")
    filter_id_1 = filters["Iravath_Filter"]
    #Gadget 1: Pie Chart - Statuses
    add_pie_chart_gadget_and_configure(dashboard_id_1, filter_id_1, "statuses", "Iravath – Total TC's Actioned - Status")
    #Gadget 2: Two Dim Stats
    add_two_dim_stats_gadget_and_configure(dashboard_id_1, filter_id_1, "customfield_12630", "customfield_11435", f"TC Actioned Summary W.r.t New && Reworked: Week_{current_week:02d}")
    #Gadget 3: Pie Chart - customfield_11435
    add_pie_chart_gadget_and_configure(dashboard_id_1, filter_id_1, "customfield_11435", "Iravath – Total TC's Actioned")

    # Dashboard_2: NDT_BOT_Week_{current_week}_{current_year}_Summary
    dash_name_2 = f"NDT_BOT_Week_{current_week:02d}_{current_year}_Summary"
    print(f"Creating dashboard: {dash_name_2}")
    dashboard_id_2 = create_dashboard(dash_name_2)
    set_dashboard_layout(dashboard_id_2, "A")
    filter_id_2 = filters["ND_TEST_BOT_Filter"]
    #Gadget 1: Pie Chart - Statuses
    add_pie_chart_gadget_and_configure(dashboard_id_2, filter_id_2, "statuses", "NDT_BOT – Total TC's Actioned - Status")
    #Gadget 2: Two Dim Stats
    add_two_dim_stats_gadget_and_configure(dashboard_id_2, filter_id_2, "customfield_12630", "customfield_11435", f"TC Actioned Summary W.r.t New && Reworked: Week_{current_week:02d}")
    #Gadget 3: Pie Chart - customfield_11435
    add_pie_chart_gadget_and_configure(dashboard_id_2, filter_id_2, "customfield_11435", "NDT_BOT – Total TC's Actioned")

    # Dashboard 3: Automation Overall - Week_{current_week}_{current_year}_Summary
    dash_name_3 = f"Automation_Overall_Week_{current_week:02d}_{current_year}_Summary"
    print(f"Creating dashboard: {dash_name_3}")
    dashboard_id_3 = create_dashboard(dash_name_3)
    set_dashboard_layout(dashboard_id_3, "A")
    filter_id_3 = filters["Automation_Overall_Filter"]
    filter_id_tasks = filters["Task_Automation_Filter"]

    #Gadget 0: Filter Results for Bugs identified past 4 week
    add_two_dim_stats_gadget_and_configure(dashboard_id_3, 21935, "priorities", "statuses", "Last 4 weeks Bugs Identified Through Automation")
    #Gadget 0: Filter Results for Bugs status vs priority this week
    add_two_dim_stats_gadget_and_configure(dashboard_id_3, 21752, "priorities", "statuses", "Bugs_Identified_Over_Previous_Week")
    # Gadget 0: Filter Results for Bugs identified this week
    add_filter_results_gadget_and_configure(dashboard_id_3, 21752, "Bugs_Identified_Over_Previous_Week")
    # Gadget 1: Filter Results for Tasks
    add_filter_results_gadget_and_configure(dashboard_id_3, filter_id_tasks, f"Overall_Task_Automation_Summary_Week{current_week:02d}")
    # Gadget 2: Filter Results for Test Cases
    add_filter_results_gadget_and_configure(dashboard_id_3, filter_id_3, f"Overall_TestCases_Automation_Summary_Week{current_week:02d}")
    # Gadget 3: Pie Chart - Statuses
    add_pie_chart_gadget_and_configure(dashboard_id_3, filter_id_3, "statuses", "Total TC's Actioned - Status")
    # Gadget 4: Two Dim Stats
    add_two_dim_stats_gadget_and_configure(dashboard_id_3, filter_id_3, "customfield_12630", "customfield_11435", "TC Actioned Summary W.r.t New && Reworked:")
    # Gadget 5: Pie Chart - customfield_11435
    add_pie_chart_gadget_and_configure(dashboard_id_3, filter_id_3, "customfield_11435", "Total TC's Actioned")

    # Dashboard 4: Week-{current_week}-{current_year}POC_Vs_Services
    dash_name_4 = f"Week-{current_week:02d}-{current_year}-POC_Vs_Services"
    print(f"Creating dashboard: {dash_name_4}")
    dashboard_id_4 = create_dashboard(dash_name_4)
    set_dashboard_layout(dashboard_id_4, "A")
    filter_id_5 = filters["Overall_Task_TC_Automation_Filter"]
    #Gadget 1: Two Dim Stats - POC vs Services
    add_two_dim_stats_gadget_and_configure(dashboard_id_4, filter_id_5, "customfield_11435", "customfield_12758", f"Automation_Status_POC_vs_Service_week_{current_week:02d}", numberToShow=50)
    #Gadget 2: Two Dim Stats - Services vs POC
    add_two_dim_stats_gadget_and_configure(dashboard_id_4, filter_id_5, "customfield_12758", "customfield_11435", f"Automation_Status_Service_vs_POC_week_{current_week:02d}", numberToShow=50)
    # #Gadget 3: Two Dim Stats - Test Cases POC vs Services
    # add_two_dim_stats_gadget_and_configure(dashboard_id_4, filter_id_4, "customfield_11435", "customfield_12758", f"TestCase_Status_POC_vs_Service_week_{current_week:02d}", numberToShow=50)
    # #Gadget 4: Two Dim Stats - Test Cases Services vs POC
    # add_two_dim_stats_gadget_and_configure(dashboard_id_4, filter_id_4, "customfield_12758", "customfield_11435", f"TestCase_Status_Service_vs_POC_week_{current_week:02d}", numberToShow=50)
