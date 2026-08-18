from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib
import pandas as pd
import numpy as np

script_path = Path().resolve()
data_path = script_path.parent /'data/bank'/'bank.csv'
data = pd.read_csv(data_path,sep=';')
#print(data.head())

#Guardamos en DataFrames distintos las variables predictorias 'X' y la variable objetivo 'Y'

X = data.drop(['default','day','month','duration','pdays','previous','poutcome','contact','y'],axis=1)
Y = data['y'].map({'no': 0, 'yes': 1})
#print(X.head())
#print(Y.head())

# Seleccionamos la proporción de datos de prueba al 20%

X_train,X_test,Y_train,Y_test = train_test_split(
    X,Y,test_size = 0.2, random_state=42,stratify= Y
)

# Definimos cuales son las variables numércias y categóricas para realizar la transformación
numeric_features = ['age','balance','campaign']
cat_features = ['job','marital','education','housing','loan']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('cat', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'), cat_features)
    ]
)

model = Pipeline(
    steps= [('preprocessor',preprocessor),
            ('classifier', LogisticRegression(class_weight='balanced',max_iter=1000, random_state=42))
            ]
)

model.fit(X_train,Y_train)

#Guardamos el pipeline
#joblib.dump(model,'pipeline_deposito_bancario.joblib')

prediction = model.predict(X_test)
accuracy = accuracy_score(Y_test,prediction)
print(f'Accuracy: {accuracy:.4f}')
print(classification_report(Y_test, prediction, zero_division=0))