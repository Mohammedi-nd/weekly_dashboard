import requests
import json
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

JIRA_BASE_URL = "https://netradyne.atlassian.net"
USERNAME = os.getenv("JIRA_USERNAME")
API_TOKEN = os.getenv("JIRA_API_TOKEN")

if not USERNAME or not API_TOKEN:
    raise ValueError("JIRA_USERNAME and JIRA_API_TOKEN must be set in environment variables or .env file")

# Get current week and year
current_date = datetime.now()
current_week = current_date.isocalendar()[1]  # ISO week number
current_year = current_date.year    

prev_week_date = current_date - timedelta(weeks=1)
prev_week = prev_week_date.isocalendar()[1]
prev_year = prev_week_date.year

# Filter 1: Iravath Tracker
Iravath_Filter = f"Week_{current_week:02d}_{current_year}_Iravath_Tracker"
Iravath_Filter_JQL = f'''project = ITN 
AND type = "Test Case" 
AND "automated in[Dropdown]" in (Iravath, "Both Iravath and ND_TEST_BOT") 
AND "Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}", "Rework-week{current_week:02d}-{current_year}")'''
Iravath_Filter_DESCRIPTION = f"Iravath filter for week {current_week} of {current_year}."

Iravath_New_TC_Filter = f"Week_{current_week:02d}_{current_year}_Iravath_New_TC"
Iravath_New_TC_Filter_JQL = f'''project = ITN 
AND type = "Test Case" 
AND "automated in[Dropdown]" in (Iravath, "Both Iravath and ND_TEST_BOT") 
AND "Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}", "Rework-week{current_week:02d}-{current_year}") AND cf[12630] = New-week{current_week:02d}-{current_year}'''
Iravath_New_TC_Filter_DESCRIPTION = f"Iravath New TC filter for week {current_week} of {current_year}."

Iravath_Rework_TC_Filter = f"Week_{current_week:02d}_{current_year}_Iravath_Rework_TC"
Iravath_Rework_TC_Filter_JQL = f'''project = ITN 
AND type = "Test Case" 
AND "automated in[Dropdown]" in (Iravath, "Both Iravath and ND_TEST_BOT") 
AND "Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}", "Rework-week{current_week:02d}-{current_year}") AND cf[12630] = Rework-week{current_week:02d}-{current_year}'''
Iravath_Rework_TC_Filter_DESCRIPTION = f"Iravath Rework TC filter for week {current_week} of {current_year}."

#Filter 2: ND_TEST_BOT New TC
ND_TEST_BOT_New_TC_Filter = f"Week_{current_week:02d}_{current_year}_ND_TEST_BOT_New_TC"
ND_TEST_BOT_New_TC_Filter_JQL = f'''project = ITN AND type = "Test Case" 
AND "automated in[dropdown]" in (nd_test_bot, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND "Rework week[Labels]" = "New-week{current_week:02d}-{current_year}" '''
ND_TEST_BOT_New_TC_Filter_DESCRIPTION = f"ND_TEST_BOT New TC filter for week {current_week} of {current_year}."

# Filter : ND_TEST_BOT Summary
ND_TEST_BOT_Filter = f"NTD_BOT_Week_{current_week:02d}_{current_year}_Summary"
ND_TEST_BOT_Filter_JQL = f'''project = ITN 
AND type = "Test Case" 
AND "automated in[dropdown]" in (nd_test_bot, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}") OR "Rework week[Labels]" in ("Rework-week{current_week:02d}-{current_year}"))'''
ND_TEST_BOT_Filter_DESCRIPTION = f"ND_TEST_BOT Summary filter for week {current_week} of {current_year}."

#Filter : ND_TEST_BOT Rework TC
ND_TEST_BOT_Rework_TC_Filter = f"Week_{current_week:02d}_{current_year}_ND_TEST_BOT_Rework_TC"
ND_TEST_BOT_Rework_TC_Filter_JQL = f'''project = ITN AND type = "Test Case" 
AND "automated in[dropdown]" in (nd_test_bot, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in (New-week{current_week:02d}-{current_year}) OR "Rework week[Labels]" in (Rework-week{current_week:02d}-{current_year})) AND cf[12630] = Rework-week{current_week:02d}-{current_year}'''
ND_TEST_BOT_Rework_TC_Filter_DESCRIPTION = f"ND_TEST_BOT Rework TC filter for week {current_week} of {current_year}."

# Filter 3: Week Tracker (using week 44 as specified)
Automation_Overall_Filter = f"Automation_Week{current_week:02d}_{current_year}_Overall_Summary"
Automation_Overall_JQL = f'''project = ITN 
AND type = "Test Case" 
AND "automated in[dropdown]" IN (nd_test_bot,Iravath, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}") OR "Rework week[Labels]" in ("Rework-week{current_week:02d}-{current_year}"))'''
Automation_Overall_DESCRIPTION = f"Week Tracker filter for week {current_week} with week 44 labels of {current_year}."

Overall_New_TC_Filter = f"Week_{current_week:02d}_{current_year}_Overall_New_TC"
Overall_New_TC_Filter_JQL = f'''project = ITN AND type = "Test Case" 
AND "automated in[dropdown]" in (nd_test_bot, iravath, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in (New-week{current_week:02d}-{current_year}) OR "Rework week[Labels]" in (Rework-week{current_week:02d}-{current_year})) AND cf[12630] = New-week{current_week:02d}-{current_year}'''
Overall_New_TC_Filter_DESCRIPTION = f"Overall New TC filter for week {current_week} of {current_year}."

Overall_Rework_TC_Filter = f"Week_{current_week:02d}_{current_year}_Overall_Rework_TC"
Overall_Rework_TC_Filter_JQL = f'''project = ITN AND type = "Test Case" 
AND "automated in[dropdown]" in (nd_test_bot, iravath, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in (New-week{current_week:02d}-{current_year}) OR "Rework week[Labels]" in (Rework-week{current_week:02d}-{current_year})) AND cf[12630] = Rework-week{current_week:02d}-{current_year}'''
Overall_Rework_TC_Filter_DESCRIPTION = f"Overall Rework TC filter for week {current_week} of {current_year}."

# Filter 4: Overall Task Automation Summary
Task_Automation_Filter = f"Overall_Task_Automation_Summary_Week{current_week:02d}_{current_year}"
Task_Automation_JQL = f'''project = ITN 
AND type = Task 
AND "automated in[dropdown]" in (nd_test_bot, Iravath, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}") OR "Rework week[Labels]" in ("Rework-week{current_week:02d}-{current_year}"))'''
Task_Automation_DESCRIPTION = f"Overall Task Automation Summary for week {current_week} of {current_year}."

Overall_Task_TC_Automation_Filter = f"Overall_Task_TC_Automation_Summary_Week{current_week:02d}_{current_year}"
Overall_Task_TC_Automation_JQL = f'''project = ITN 
AND type IN ("Test Case",Task) 
AND "automated in[dropdown]" in (nd_test_bot, Iravath, fleetedge, "Both Iravath and ND_TEST_BOT") 
AND ("Rework week[Labels]" in ("New-week{current_week:02d}-{current_year}") OR "Rework week[Labels]" in ("Rework-week{current_week:02d}-{current_year}"))'''
Overall_Task_TC_Automation_DESCRIPTION = f"Overall Task and Test Case Automation Summary for week {current_week} of {current_year}."

def create_single_filter(filter_name, filter_jql, filter_description):
    """Helper function to create a single filter"""
    print(f"Creating filter: {filter_name}")
    print(f"JQL: {filter_jql}")
    print(f"Description: {filter_description}")
    print("-" * 80)
    
    url = f"{JIRA_BASE_URL}/rest/api/3/filter"

    payload = {
        "name": filter_name,
        "jql": filter_jql,
        "description": filter_description,
         "sharePermissions": [
            {"type": "authenticated"}
        ],
        "favourite": True
    }

    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )

    if response.status_code in [200, 201]:
        filter_id = response.json().get("id")
        print("✅ Filter created successfully!")
        print("Filter ID:", filter_id)
        print("Filter URL:", response.json().get("viewUrl"))
        print()
        return filter_id
    else:
        print("❌ Failed to create filter:")
        print(response.status_code, response.text)
        print()
        return None

def create_filters():
    """Create all four filters and return their IDs in a dictionary."""
    print(f"Creating filters for Week {current_week} of {current_year}")
    print("=" * 80)
    filter_ids = {}
    # Create Filter 1: Iravath Tracker
    print("Creating Iravath Filter...")
    url = f"{JIRA_BASE_URL}/rest/api/3/filter"
    payload = {
        "name": Iravath_Filter,
        "jql": Iravath_Filter_JQL,
        "description": Iravath_Filter_DESCRIPTION,
        "sharePermissions": [
            {"type": "authenticated"}
        ],
        "favourite": True
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        filter_id = response.json().get("id")
        filter_ids["Iravath_Filter"] = filter_id
        print(f"Iravath Filter ID: {filter_id}")
        success_1 = True
    else:
        print("❌ Failed to create Iravath Filter:", response.status_code, response.text)
        success_1 = False
    # Create Filter 2: ND_TEST_BOT Summary
    print("Creating ND_TEST_BOT New TC Filter...")
    payload = {
        "name": ND_TEST_BOT_New_TC_Filter,
        "jql": ND_TEST_BOT_New_TC_Filter_JQL,
        "description": ND_TEST_BOT_New_TC_Filter_DESCRIPTION,
         "sharePermissions": [
            {"type": "authenticated"}
        ],
        "favourite": True
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        filter_id = response.json().get("id")
        filter_ids["ND_TEST_BOT_New_TC_Filter"] = filter_id
        print(f"ND_TEST_BOT New TC Filter ID: {filter_id}")
        success_2 = True
    else:
        print("❌ Failed to create ND_TEST_BOT New TC Filter:", response.status_code, response.text)
        success_2 = False
    # Create Filter 3: Automation Overall Summary
    print("Creating Automation Overall Filter...")
    payload = {
        "name": Automation_Overall_Filter,
        "jql": Automation_Overall_JQL,
        "description": Automation_Overall_DESCRIPTION,
         "sharePermissions": [
            {"type": "authenticated"}
        ],
        "favourite": True
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        filter_id = response.json().get("id")
        filter_ids["Automation_Overall_Filter"] = filter_id
        print(f"Automation Overall Filter ID: {filter_id}")
        success_3 = True
    else:
        print("❌ Failed to create Automation Overall Filter:", response.status_code, response.text)
        success_3 = False
    # Create Filter 4: Task Automation Summary
    print("Creating Task Automation Filter...")
    payload = {
        "name": Task_Automation_Filter,
        "jql": Task_Automation_JQL,
        "description": Task_Automation_DESCRIPTION,
         "sharePermissions": [
            {"type": "authenticated"}
        ],
        "favourite": True
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        filter_id = response.json().get("id")
        filter_ids["Task_Automation_Filter"] = filter_id
        print(f"Task Automation Filter ID: {filter_id}")
        success_4 = True
    else:
        print("❌ Failed to create Task Automation Filter:", response.status_code, response.text)
        success_4 = False

    print("Creating Overall Task and Test Case Automation Filter...")
    payload = {
        "name": Overall_Task_TC_Automation_Filter,
        "jql": Overall_Task_TC_Automation_JQL,
        "description": Overall_Task_TC_Automation_DESCRIPTION,
         "sharePermissions": [
            {"type": "authenticated"}
        ],
        "favourite": True
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        filter_id = response.json().get("id")
        filter_ids["Overall_Task_TC_Automation_Filter"] = filter_id
        print(f"Overall Task and Test Case Automation Filter ID: {filter_id}")
        success_5 = True
    else:
        print("❌ Failed to create Overall Task and Test Case Automation Filter:", response.status_code, response.text)
        success_5 = False
    # Summary
    print("=" * 80)
    print("SUMMARY:")
    print(f"Filter 1 (Iravath): {'✅ Success' if success_1 else '❌ Failed'}")
    print(f"Filter 2 (ND_TEST_BOT Summary): {'✅ Success' if success_2 else '❌ Failed'}")
    print(f"Filter 3 (Automation Overall): {'✅ Success' if success_3 else '❌ Failed'}")
    print(f"Filter 4 (Task Automation): {'✅ Success' if success_4 else '❌ Failed'}")
    print(f"Filter 5 (Task and Test Case Automation): {'✅ Success' if success_5 else '❌ Failed'}")
    success_count = sum([success_1, success_2, success_3, success_4, success_5])
    if success_count == 5:
        print("All five filters created successfully!")
    elif success_count == 4:
        print("⚠️  Four out of five filters created successfully.")
    elif success_count == 3:
        print("⚠️  Three out of five filters created successfully.")
    elif success_count == 2:
        print("⚠️  Two out of five filters created successfully.")
    elif success_count == 1:
        print("⚠️  Only one filter was created successfully.")
    else:
        print("All filters failed to create.")
    # print("\nAll Filter IDs:")
    # for k, v in filter_ids.items():
    #     print(f"{k}: {v}")

    # create_single_filter(Iravath_New_TC_Filter, Iravath_New_TC_Filter_JQL, Iravath_New_TC_Filter_DESCRIPTION)
    # create_single_filter(Iravath_Rework_TC_Filter, Iravath_Rework_TC_Filter_JQL, Iravath_Rework_TC_Filter_DESCRIPTION)
    # create_single_filter(ND_TEST_BOT_New_TC_Filter, ND_TEST_BOT_New_TC_Filter_JQL, ND_TEST_BOT_New_TC_Filter_DESCRIPTION)
    # create_single_filter(ND_TEST_BOT_Rework_TC_Filter, ND_TEST_BOT_Rework_TC_Filter_JQL, ND_TEST_BOT_Rework_TC_Filter_DESCRIPTION)
    # create_single_filter(Overall_New_TC_Filter, Overall_New_TC_Filter_JQL, Overall_New_TC_Filter_DESCRIPTION)
    # create_single_filter(Overall_Rework_TC_Filter, Overall_Rework_TC_Filter_JQL, Overall_Rework_TC_Filter_DESCRIPTION)

    # Create previous week filters
    # Iravath_New_TC_Filter_prev = f"Week_{prev_week:02d}_{prev_year}_Iravath_New_TC"
    # Iravath_New_TC_Filter_JQL_prev = f'''project = ITN \nAND type = "Test Case" \nAND "automated in[Dropdown]" in (Iravath, "Both Iravath and ND_TEST_BOT") \nAND "Rework week[Labels]" in ("New-week{prev_week:02d}-{prev_year}", "Rework-week{prev_week:02d}-{prev_year}") AND cf[12630] = New-week{prev_week:02d}-{prev_year}'''
    # Iravath_New_TC_Filter_DESCRIPTION_prev = f"Iravath New TC filter for week {prev_week} of {prev_year}."

    # Iravath_Rework_TC_Filter_prev = f"Week_{prev_week:02d}_{prev_year}_Iravath_Rework_TC"
    # Iravath_Rework_TC_Filter_JQL_prev = f'''project = ITN \nAND type = "Test Case" \nAND "automated in[Dropdown]" in (Iravath, "Both Iravath and ND_TEST_BOT") \nAND "Rework week[Labels]" in ("New-week{prev_week:02d}-{prev_year}", "Rework-week{prev_week:02d}-{prev_year}") AND cf[12630] = Rework-week{prev_week:02d}-{prev_year}'''
    # Iravath_Rework_TC_Filter_DESCRIPTION_prev = f"Iravath Rework TC filter for week {prev_week} of {prev_year}."

    # ND_TEST_BOT_New_TC_Filter_prev = f"Week_{prev_week:02d}_{prev_year}_ND_TEST_BOT_New_TC"
    # ND_TEST_BOT_New_TC_Filter_JQL_prev = f'''project = ITN AND type = "Test Case" \nAND "automated in[dropdown]" in (nd_test_bot, fleetedge, "Both Iravath and ND_TEST_BOT") \nAND ("Rework week[Labels]" in (New-week{prev_week:02d}-{prev_year}) OR "Rework week[Labels]" in (Rework-week{prev_week:02d}-{prev_year})) AND cf[12630] = New-week{prev_week:02d}-{prev_year}'''
    # ND_TEST_BOT_New_TC_Filter_DESCRIPTION_prev = f"ND_TEST_BOT New TC filter for week {prev_week} of {prev_year}."

    # ND_TEST_BOT_Rework_TC_Filter_prev = f"Week_{prev_week:02d}_{prev_year}_ND_TEST_BOT_Rework_TC"
    # ND_TEST_BOT_Rework_TC_Filter_JQL_prev = f'''project = ITN AND type = "Test Case" \nAND "automated in[dropdown]" in (nd_test_bot, fleetedge, "Both Iravath and ND_TEST_BOT") \nAND ("Rework week[Labels]" in (New-week{prev_week:02d}-{prev_year}) OR "Rework week[Labels]" in (Rework-week{prev_week:02d}-{prev_year})) AND cf[12630] = Rework-week{prev_week:02d}-{prev_year}'''
    # ND_TEST_BOT_Rework_TC_Filter_DESCRIPTION_prev = f"ND_TEST_BOT Rework TC filter for week {prev_week} of {prev_year}."

    # Overall_New_TC_Filter_prev = f"Week_{prev_week:02d}_{prev_year}_Overall_New_TC"
    # Overall_New_TC_Filter_JQL_prev = f'''project = ITN AND type = "Test Case" \nAND "automated in[dropdown]" in (nd_test_bot, iravath, fleetedge, "Both Iravath and ND_TEST_BOT") \nAND ("Rework week[Labels]" in (New-week{prev_week:02d}-{prev_year}) OR "Rework week[Labels]" in (Rework-week{prev_week:02d}-{prev_year})) AND cf[12630] = New-week{prev_week:02d}-{prev_year}'''
    # Overall_New_TC_Filter_DESCRIPTION_prev = f"Overall New TC filter for week {prev_week} of {prev_year}."

    # Overall_Rework_TC_Filter_prev = f"Week_{prev_week:02d}_{prev_year}_Overall_Rework_TC"
    # Overall_Rework_TC_Filter_JQL_prev = f'''project = ITN AND type = "Test Case" \nAND "automated in[dropdown]" in (nd_test_bot, iravath, fleetedge, "Both Iravath and ND_TEST_BOT") \nAND ("Rework week[Labels]" in (New-week{prev_week:02d}-{prev_year}) OR "Rework week[Labels]" in (Rework-week{prev_week:02d}-{prev_year})) AND cf[12630] = Rework-week{prev_week:02d}-{prev_year}'''
    # Overall_Rework_TC_Filter_DESCRIPTION_prev = f"Overall Rework TC filter for week {prev_week} of {prev_year}."

    # create_single_filter(Iravath_New_TC_Filter_prev, Iravath_New_TC_Filter_JQL_prev, Iravath_New_TC_Filter_DESCRIPTION_prev)
    # create_single_filter(Iravath_Rework_TC_Filter_prev, Iravath_Rework_TC_Filter_JQL_prev, Iravath_Rework_TC_Filter_DESCRIPTION_prev)
    # create_single_filter(ND_TEST_BOT_New_TC_Filter_prev, ND_TEST_BOT_New_TC_Filter_JQL_prev, ND_TEST_BOT_New_TC_Filter_DESCRIPTION_prev)
    # create_single_filter(ND_TEST_BOT_Rework_TC_Filter_prev, ND_TEST_BOT_Rework_TC_Filter_JQL_prev, ND_TEST_BOT_Rework_TC_Filter_DESCRIPTION_prev)
    # create_single_filter(Overall_New_TC_Filter_prev, Overall_New_TC_Filter_JQL_prev, Overall_New_TC_Filter_DESCRIPTION_prev)
    # create_single_filter(Overall_Rework_TC_Filter_prev, Overall_Rework_TC_Filter_JQL_prev, Overall_Rework_TC_Filter_DESCRIPTION_prev)

    return filter_ids
