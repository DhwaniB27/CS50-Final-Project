from functions import train_model, prediction, setup
import argparse

parser = argparse.ArgumentParser(prog='Linreg',description='Linear regression on housing data')
parser.add_argument('functionality', help='the function to be performed, \'train\' or \'predict\'')
args = parser.parse_args()

if args.functionality == 'train' :
    csvpath = input('Enter path to csv file: ')
    try:
        setup(csvpath)
        train_model('housing.db')
    except FileNotFoundError:
        print('file not found, check your folders.')
    except:
        print('Error occured, try again.')
elif args.functionality == 'predict' :
    try:
        rm = float(input('Enter average number of rooms per dwelling: '))
        lsat = float(input('Enter % lower status of the population: '))
        ptratio = float(input('Enter pupil-teacher ratio by town: '))
        feat = [rm, lsat, ptratio]
        prediction(feat)
    except:
        print("Invalid Input, try again by entering float values for all features")
else :
    print('Error, use either \'train\' or \'predict\' while running this file')