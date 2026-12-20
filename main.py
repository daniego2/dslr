import pandas as pd
import sys

def main (dataset):
    try:
        df = (pd.read_csv(dataset))
        df = df.select_dtypes(include="number") # Only numeric values
        # Count 
        for field, columna in df.count(0).items():
            print(field, columna)
    

    except Exception as e:
        print (f"Error: {e}")

def original_describe(dataset):
    try:
        df = (pd.read_csv(dataset))
        print(df.describe())
    except Exception as e:
        print (f"Error: {e}")

    
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print ("Put dataset as argument")
        sys.exit(1)
    csv = sys.argv[1]
    main(csv)
    original_describe(csv)