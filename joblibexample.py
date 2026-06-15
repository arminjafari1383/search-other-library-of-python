import joblib
from sklearn.model_selection import GridSearchCV
from dask.distributed import Client, LocalCluster
from 

# create a Local Dask cluster
cluster = LocalCluster()
client = Client(cluster)
grid_search = GridSearchCV(estimator,param_grid,n_jobs=-1)

with joblib.parallel_backend("dask",scatter=[X,y]):
    grid_search.fit(X,y)
