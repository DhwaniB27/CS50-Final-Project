import pandas as pd
import sqlite3 
import joblib
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error


def train_model(dbpath):
    # data pull
    con = sqlite3.connect(dbpath)
    query = 'SELECT * FROM data;'
    df = pd.read_sql_query(query, con)
    con.close()
    # data split
    X_train, X_test, y_train, y_test = train_test_split(df.iloc[:,:-1],df.iloc[:,-1],train_size=0.8)
    # train model and evaluate
    reg = LinearRegression().fit(X_train,y_train)
    # print R^2 metrics
    print(reg.score(X_test,y_test),'gives the accuracy of this model.')
    # print error
    y_pred = reg.predict(X_test)
    print(mean_squared_error(y_test, y_pred),'gives the error of the model.')
    # save model 
    joblib.dump(reg,'linreg.pkl')                                                                                                                                                                                     # type: ignore


def prediction(features_list):
    # load model
    reg = joblib.load('linreg.pkl')
    # run prediction based on feature list(ordered)
    X=pd.DataFrame([features_list],columns=[ 'RM','LSTAT','PTRATIO'])
    medv = reg.predict(X)
    # print result
    print(f'the estimated price is ${medv[0]}')


def setup(csvpath):
    df = pd.read_csv(csvpath)
    con = sqlite3.connect('housing.db')
    df.to_sql('data',con, if_exists='replace',index=False)
    con.close()