from flaml import AutoML
from pathlib import Path
from src.logger import logger

#Define path_lib
path_lib =  Path(__file__).parent.parent


#Define path_root
path_root = path_lib/"logs"

def model_build(X_train_resample, y_train_resample):
    try:
        automl = AutoML()
        automl_Settings = {
            "time_budget" : 60,   # in seconds
            "metric" : "accuracy",       #Primary metrics for hyperparameter optimization
            "task" : "classification", #task type
            "log_file_name" : path_root/"flaml.log",  #flaml file name
    
    }
        automl.fit(X_train_resample,y_train_resample,**automl_Settings)   #Seen data
        return automl
    
    except Exception as e:
        logger.exception(f'Exception occurs {e}')
    raise