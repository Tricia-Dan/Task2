# config.py
# This file is used for Task 3 — merge conflict practice
#
# Both branches in this task will change the same lines below.
# That is what creates the conflict.

MODEL_NAME    = "RandomForest"
N_ESTIMATORS  = 100
MAX_DEPTH     = 5
TEST_SIZE     = 0.2
RANDOM_STATE  = 42
LEARNING_RATE = 0.1
METRIC        = "roc_auc"


if __name__ == "__main__":
    print("Model Configuration")
    print(f"Model:         {MODEL_NAME}")
    print(f"Estimators:    {N_ESTIMATORS}")
    print(f"Max Depth:     {MAX_DEPTH}")
    print(f"Test Size:     {TEST_SIZE}")
    print(f"Random State:  {RANDOM_STATE}")
    print(f"Learning Rate: {LEARNING_RATE}")
    print(f"Metric:        {METRIC}")
