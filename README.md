# DSCD-2-Mini-sistema-de-inferencia-con-Regresi-n-Log-stica
Aquí encontrará evidencias del funcionamiento del sistema y algunas preguntas interesantes:

# Caso A: Inferencia Válida
![Texto alternativo](images/streamlit_A.png)
# Caso B: Inferencia con Error
![Texto alternativo](images/streamlit_B.png)


1. ## ¿Por qué el modelo se entrena fuera de la API y no dentro de /predict?

    - Como el entrenamiento es una tarea intensiva de Cómputo y tiempo (Aunque en nuestro caso no tarda demasiado), 
    si el modelo se entrena dentro del /predict, cada una de las solicitudes que se hagan en la web deberían entrenar
    el modelo cada vez que se solicite, lo que demoraría la respuesta.

2. ## ¿Por qué es importante utilizar durante inferencia exactamente el mismo preprocesamiento utilizado durante entrenamiento?

    - Porque el modelo aprendió a interpretar los datos bajo una escala y un formato ya determinados, por lo que 
    cambiarlos hará que el modelo entregue predicciones erróneas.

3. ## ¿Qué diferencia existe entre predict() y predict_proba() en este problema?

    - El predict() devuelve alguna de las clases discretas que definimos (0 ó 1) de acuerdo al umbral que hayamos
    asisgnado al modelo. El predict_proba() retorna un array con las probabilidades de cada clase, por ejemplo [0.3,0.7].

4. ## Si el modelo devuelve una probabilidad de 0.72, ¿qué significa ese valor y qué NO significa?

    - Este valor significa que el cliente tiene un 72% de probabilidad de pertenecer a la clase 1. Aún así,
    no significa que sea seguro que ciente contrate el servicio, porque aún sigue existiendo un 28% de probabilidades de que sea así.

5. ## ¿Por qué duration no debería utilizarse en este sistema si queremos hacer la predicción antes de contactar al cliente?

    - Porque la idea del proyecto es calcular hacia que personas enfocar la campaña para obtener alguna certeza de 
    éxito, en este escenario aún no se habrá realiazdo ninguna llamada al cliente, por lo que sería un dato que no
    es relevante para el modelo.

6. ## ¿Qué ocurriría si mañana cambia la estructura de los datos enviados por el frontend?

    - Si cambio la estructura de los datos en el frontend sin cambiarlo en la API primero, voy a obtener un error 
    reportado por la API, pues la estructura de los datos nos corresponde con lo esperado. 
