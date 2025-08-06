
import requests
import urllib3
from dateutil import parser
import datetime
import time

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Strava API endpoints and parameters
auth_url = "https://www.strava.com/oauth/token"
activites_url = "https://www.strava.com/api/v3/athlete/activities"
time_beginning = 1735689600 # epoch timestamp 1/1/2025
time_end = 1767225599 # epoch timestamp 12/31/2025
window = 3 # number of weeks to consider

# Data accumulation variables
bike_time = 0
bike_vert = 0
bike_miles = 0

ebike_time = 0
ebike_vert = 0
ebike_miles = 0

foot_time = 0
foot_vert = 0
foot_miles = 0

bc_ski_time = 0
bc_ski_vert = 0
bc_ski_miles = 0

my_dataset = [] # Dataset to accumulate all pages of responses

# Payload for authentication
payload = {
    'client_id': "<replace>",
    'client_secret': '<replace>',
    'refresh_token': '<replace>',
    'grant_type': "refresh_token",
    'f': 'json'
}

res = requests.post(auth_url, data=payload, verify=False)
access_token = res.json()['access_token']

header = {'Authorization': 'Bearer ' + access_token}

def get_timestamps(n):
  """
  Calculates the epoch timestamps for the beginning of today and n weeks ago.

  Returns:
      tuple: A tuple containing two integers:
             - The epoch timestamp for the beginning of today.
             - The epoch timestamp for the beginning of the day exactly n weeks ago.
  """
  global time_beginning
  global time_end

  # Get today's date
  today = datetime.date.today()

  # Get the date four weeks ago
  n_weeks_ago = today - datetime.timedelta(weeks=n)

  # Convert dates to datetime objects at midnight (00:00:00)
  today_start = datetime.datetime.combine(today, datetime.time.min)
  n_weeks_ago_start = datetime.datetime.combine(n_weeks_ago, datetime.time.min)

  # Convert datetime objects to epoch timestamps
  today_timestamp = int(time.mktime(today_start.timetuple()))
  n_weeks_ago_timestamp = int(time.mktime(n_weeks_ago_start.timetuple()))

  time_beginning, time_end = n_weeks_ago_timestamp, today_timestamp

# Helper function to get responses page by page
def get_by_page(n):
  get_timestamps(window)
  param = {'per_page': 200, 'page': n, 'after': time_beginning, 'before': time_end}
  data = requests.get(activites_url, headers=header, params=param).json()
  return data

# Helper function to get all the activity pages
def get_all_pages() -> None:
  global my_dataset
  curr_page = 1
  data = ["placeholder starter value"] # placeholder used for 0 case
  while len(data) != 0:
    data = get_by_page(curr_page)
    my_dataset += data
    curr_page += 1
  return

def meters_to_feet(x):
    return x * 3.281

def meters_to_miles(x):
    return x / 1609

def seconds_to_hours(x):
    return x / 3600

def iter_through_dataset(sport_type):
    vals = filter(lambda x: x["sport_type"] == sport_type, my_dataset)
    for i in vals:
        print(i["name"])

def get_activity_data_by_type(response, activity_type):
    count = 0
    elapsed_time = 0
    distance = 0
    gain = 0
    for activity in response:
        if activity["sport_type"] == activity_type:
            count += 1
            elapsed_time += activity["elapsed_time"]
            distance += activity["distance"]
            gain += activity["total_elevation_gain"]
    return (seconds_to_hours(elapsed_time), meters_to_miles(distance), meters_to_feet(gain))

# Get data and add it to my_dataset
get_all_pages()

emtb_tup = get_activity_data_by_type(my_dataset, "EMountainBikeRide")
mtb_tup = get_activity_data_by_type(my_dataset, "MountainBikeRide")
run_tup = get_activity_data_by_type(my_dataset, "Run")
trail_tup = get_activity_data_by_type(my_dataset, "TrailRun")
hike_tup = get_activity_data_by_type(my_dataset, "Hike")
bc_ski_tup = get_activity_data_by_type(my_dataset, "BackcountrySki")

bike_time, bike_miles, bike_vert = mtb_tup

ebike_time, ebike_miles, ebike_vert = emtb_tup

combined_foot_tuple = tuple(x + y + z for x, y, z in zip(run_tup, hike_tup, trail_tup))

foot_time, foot_miles, foot_vert = combined_foot_tuple

bc_ski_vert += int(bc_ski_tup[2])
