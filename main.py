import load_activities
from calculate_strain import hybrid_training_load

run = (load_activities.foot_miles, load_activities.foot_vert, load_activities.foot_time, 'running')
bike = (load_activities.bike_miles, load_activities.bike_vert, load_activities.bike_time, 'biking')
ebike = (load_activities.ebike_miles, load_activities.ebike_vert, load_activities.ebike_time, 'ebiking')

total_strain = hybrid_training_load(*run) + hybrid_training_load(*bike) + hybrid_training_load(*ebike)

if __name__ == '__main__':
    print("Total strain:", int(total_strain))
    print("Target running mileage: {} - {} miles".format(int(load_activities.foot_miles / load_activities.window * .9), int(load_activities.foot_miles / load_activities.window * 1.1)))