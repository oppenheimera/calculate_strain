import sys

def hybrid_training_load(distance, elevation, time, modality):
    base_effort = {
        'running': time * 1.0,
        'skiing': time * 0.8,
        'biking': time * 0.6,
        'ebiking': time * 0.3,
        'weight_training': time * 1.1
    }
    
    distance_load = {
        'running': distance * 2.0,
        'skiing': distance * 1.2,
        'biking': distance * 0.5,
        'ebiking': distance * 0.2,
        'weight_training': 0
    }
    
    elevation_load = {
        'running': elevation * 1.5,
        'skiing': elevation * 1.0,
        'biking': elevation * 1.2,
        'ebiking': elevation * 0.6,
        'weight_training': 0
    }
    
    return base_effort[modality] + distance_load[modality] + elevation_load[modality]

if __name__ == '__main__':
    distance = float(sys.argv[1])
    elevation = float(sys.argv[2])
    time = float(sys.argv[3])
    modality = sys.argv[4]
    print(hybrid_training_load(distance, elevation, time, modality))