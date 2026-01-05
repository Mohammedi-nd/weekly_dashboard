import requests
import json
from datetime import datetime
from requests.auth import HTTPBasicAuth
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

DASHBOARD_NAME = f"Iravath_Week_{current_week:02d}_{current_year}_Summary"
DASHBOARD_DESCRIPTION = f"Iravath dashboard for week {current_week} of {current_year}"

def share_dashboard_with_group(dashboard_id=15927, group_name="jira-users",name="NDT_BOT_Week_48_2025_Summary"):
    url = f"{JIRA_BASE_URL}/rest/api/2/dashboard/{dashboard_id}"
    payload = {
        "name": name,
        "description": "",
        "sharePermissions": [
            {"type": "authenticated"}
        ],
        "editPermissions": [
            {
                "type": "user",
                "user": {
                    "accountId": "5afe4b532d47405912130bf2"
                }
            }
        ]
    }
    response = requests.put(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201, 204]:
        print(f"✅ Dashboard shared with group '{group_name}'!")
    else:
        print(f"❌ Failed to share dashboard: {response.status_code}", response.text)

def add_gadget_to_dashboard(dashboard_id, gadget_config):
    """Add a gadget to the dashboard"""
    url = f"{JIRA_BASE_URL}/rest/api/3/dashboard/{dashboard_id}/gadget"
    
    response = requests.post(
        url,
        data=json.dumps(gadget_config),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    
    if response.status_code in [200, 201]:
        print(f"✅ Gadget '{gadget_config['title']}' added successfully!")
        return True
    else:
        print(f"❌ Failed to add gadget '{gadget_config['title']}':")
        print(response.status_code, response.text)
        return False

def get_filter_by_name(filter_name):
    """Get filter ID by name"""
    url = f"{JIRA_BASE_URL}/rest/api/3/filter/search"
    params = {"filterName": filter_name}
    
    response = requests.get(
        url,
        params=params,
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    
    if response.status_code == 200:
        filters = response.json().get("values", [])
        if filters:
            return filters[0].get("id")
    return None

def get_available_stat_types():
    """Fetch available stat types for gadgets from Jira Cloud."""
    url = f"{JIRA_BASE_URL}/rest/gadget/1.0/statTypes"
    response = requests.get(url, auth=(USERNAME, API_TOKEN))
    if response.status_code == 200:
        print("Available stat types:")
        print(json.dumps(response.json(), indent=2))
        return response.json()
    else:
        print(f"Failed to fetch stat types: {response.status_code}")
        print(response.text)
        return None

def create_dashboard(dashboard_name):
    print(f"Creating dashboard: {dashboard_name}")
    # print(f"Description: {DASHBOARD_DESCRIPTION}")
    print("-" * 80)
    url = f"{JIRA_BASE_URL}/rest/api/3/dashboard"
    payload = {
        "name": dashboard_name,
        "sharePermissions": [
            {"type": "authenticated"}
        ],
        "editPermissions": [
            {
                "type": "user",
                "user": {
                    "accountId": "5afe4b532d47405912130bf2"
                }
            }
        ]
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        dashboard_id = response.json().get("id")
        print("✅ Dashboard created successfully!")
        print("Dashboard ID:", dashboard_id)
        return dashboard_id
    else:
        print("❌ Failed to create dashboard:", response.status_code, response.text)
        return None

def configure_gadget(dashboard_id, gadget_id, filter_id, stat_type):
    """Configure the pie chart gadget with the required preferences."""
    prefs_url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}/gadget/{gadget_id}/prefs.json"
    prefs_payload = {
        "up_isConfigured": True,
        "up_name": f"Week_{current_week:02d}_Iravath_Tracker",
        "up_type": "filter",
        "up_id": str(filter_id),
        "up_statType": stat_type,  # e.g. "customfield_11435"
        "up_refresh": "15",
        "up_projectOrFilterId": ""
    }
    prefs_response = requests.put(
        prefs_url,
        data=json.dumps(prefs_payload),
        headers={"Content-Type": "application/json"},
        auth=HTTPBasicAuth(USERNAME, API_TOKEN)
    )
    if prefs_response.status_code in [200, 201, 204]:
        print("✅ Gadget configured successfully!")
    else:
        print("❌ Failed to configure gadget:", prefs_response.status_code, prefs_response.text)

def set_gadget_title(dashboard_id, gadget_id, title):
    """Set the title of a gadget on the dashboard."""
    url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}/gadget/{gadget_id}/title"
    payload = {"title": title}
    response = requests.put(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=HTTPBasicAuth(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201, 204]:
        print(f"✅ Gadget title set to '{title}' successfully!")
    else:
        print(f"❌ Failed to set gadget title: {response.status_code}", response.text)

def add_pie_chart_gadget_and_configure(dashboard_id, filter_id, stat_type, title=None):
    """Add a pie chart gadget and configure it, then set its title."""
    url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}.json"
    payload = {
        "dashboardItemId": "rest/gadgets/1.0/g/com.atlassian.jira.gadgets:pie-chart-gadget/gadgets/piechart-gadget.xml",
        "type": "gadget",
        "columnIndex": "0"
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        print("✅ Pie chart gadget added successfully!")
        gadget_id = response.json()["id"]
        print("Gadget ID:", gadget_id)
        configure_gadget(dashboard_id, gadget_id, filter_id, stat_type)
        if title:
            set_gadget_title(dashboard_id, gadget_id, title)
    else:
        print("❌ Failed to add pie chart gadget:", response.status_code, response.text)

def configure_two_dim_stats_gadget(dashboard_id, gadget_id, filter_id, x_stat_type, y_stat_type,numberToShow):
    """Configure the Two Dimensional Filter Statistics gadget with the required preferences."""
    prefs_url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}/gadget/{gadget_id}/prefs.json"
    prefs_payload = {
        "up_isConfigured": True,
        "up_filterId": f"filter-{filter_id}",
        "up_xstattype": x_stat_type,
        "up_ystattype": y_stat_type,
        "up_sortBy": "natural",
        "up_sortDirection": "asc",
        "up_numberToShow": str(numberToShow),
        "up_refresh": "15",
        "up_more": False
    }
    prefs_response = requests.put(
        prefs_url,
        data=json.dumps(prefs_payload),
        headers={"Content-Type": "application/json"},
        auth=HTTPBasicAuth(USERNAME, API_TOKEN)
    )
    if prefs_response.status_code in [200, 201, 204]:
        print("✅ Two Dimensional Stats gadget configured successfully!")
    else:
        print("❌ Failed to configure Two Dimensional Stats gadget:", prefs_response.status_code, prefs_response.text)

def add_two_dim_stats_gadget_and_configure(dashboard_id, filter_id, x_stat_type, y_stat_type, title=None, numberToShow=10):
    """Add and configure a Two Dimensional Filter Statistics gadget, then set its title."""
    url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}.json"
    payload = {
        "dashboardItemId": "rest/gadgets/1.0/g/com.atlassian.jira.gadgets:two-dimensional-stats-gadget/gadgets/two-dimensional-stats-gadget.xml",
        "type": "gadget",
        "columnIndex": "0"
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        print("✅ Two Dimensional Stats gadget added successfully!")
        gadget_id = response.json()["id"]
        print("Gadget ID:", gadget_id)
        configure_two_dim_stats_gadget(dashboard_id, gadget_id, filter_id, x_stat_type, y_stat_type, numberToShow)
        if title:
            set_gadget_title(dashboard_id, gadget_id, title)
    else:
        print("❌ Failed to add Two Dimensional Stats gadget:", response.status_code, response.text)

def get_twodim_stats(filter_id, x_stat_type, y_stat_type):
    """Fetch generated stats for the two dimensional gadget."""
    url = f"{JIRA_BASE_URL}/rest/gadget/1.0/twodimensionalfilterstats/generate?filterId=filter-{filter_id}&xstattype={x_stat_type}&ystattype={y_stat_type}&sortDirection=asc&sortBy=natural&numberToShow=10"
    response = requests.get(url, auth=(USERNAME, API_TOKEN))
    if response.status_code == 200:
        print("Generated Two Dimensional Stats:")
        print(json.dumps(response.json(), indent=2))
        return response.json()
    else:
        print(f"Failed to fetch two dimensional stats: {response.status_code}")
        print(response.text)
        return None

def configure_filter_results_gadget(dashboard_id, gadget_id, filter_id):
    """Configure the Filter Results gadget with the required preferences."""
    prefs_url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}/gadget/{gadget_id}/prefs.json"
    prefs_payload = {
        "up_isConfigured": True,
        "up_num": "50",
        "up_refresh": "15",
        "up_columnNames": "issuetype|issuekey|summary|priority",
        "up_filterId": str(filter_id)
    }
    prefs_response = requests.put(
        prefs_url,
        data=json.dumps(prefs_payload),
        headers={"Content-Type": "application/json"},
        auth=HTTPBasicAuth(USERNAME, API_TOKEN)
    )
    if prefs_response.status_code in [200, 201, 204]:
        print("✅ Filter Results gadget configured successfully!")
    else:
        print("❌ Failed to configure Filter Results gadget:", prefs_response.status_code, prefs_response.text)

def add_filter_results_gadget_and_configure(dashboard_id, filter_id, title=None):
    """Add and configure a Filter Results gadget, then set its title."""
    url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}.json"
    payload = {
        "dashboardItemId": "rest/gadgets/1.0/g/com.atlassian.jira.gadgets:filter-results-gadget/gadgets/filter-results-gadget.xml",
        "type": "gadget",
        "columnIndex": "0"
    }
    response = requests.post(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201]:
        print("✅ Filter Results gadget added successfully!")
        gadget_id = response.json()["id"]
        print("Gadget ID:", gadget_id)
        configure_filter_results_gadget(dashboard_id, gadget_id, filter_id)
        if title:
            set_gadget_title(dashboard_id, gadget_id, title)
    else:
        print("❌ Failed to add Filter Results gadget:", response.status_code, response.text)

def set_dashboard_layout(dashboard_id, layout="A"):
    """Set the dashboard layout before adding gadgets."""
    url = f"{JIRA_BASE_URL}/rest/dashboards/1.0/{dashboard_id}/layout"
    payload = {"layout": layout}
    response = requests.put(
        url,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        auth=HTTPBasicAuth(USERNAME, API_TOKEN)
    )
    if response.status_code in [200, 201, 204]:
        print(f"✅ Dashboard layout set to '{layout}' successfully!")
    else:
        print(f"❌ Failed to set dashboard layout: {response.status_code}", response.text)

if __name__ == "__main__":
    # get_available_stat_types()
    # create_dashboard()
    # set_dashboard_layout(15850, "A")
    # iravath_filter_name = f"Week_{current_week:02d}_Iravath_Tracker"
    # filter_id = get_filter_by_name(iravath_filter_name)
    # stat_type = "customfield_11435"  # Replace with your statType
    # add_pie_chart_gadget_and_configure(15850, filter_id, stat_type)
    # add_pie_chart_gadget_and_configure(15850, filter_id, "statuses")
    # add_filter_results_gadget_and_configure(15850, filter_id)
    # x_stat_type = "customfield_11435"  # Replace with your xStatType
    # y_stat_type = "customfield_12630"         # Replace with your yStatType
    # add_two_dim_stats_gadget_and_configure(15850, filter_id, x_stat_type, y_stat_type)
    # get_twodim_stats(filter_id, x_stat_type, y_stat_type)
    share_dashboard_with_group()
