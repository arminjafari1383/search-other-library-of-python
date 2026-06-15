from joblib import Parallel, delayed,parallel_backend
from ray.util.joblib import register_ray
import ray

register_ray()

ray.init(ignore_reinit_error=True)

def neg(x):
    return -x

with parallel_backend("ray"):
    result = Parallel()(delayed(neg)(i+1)for i in range(5))

print(result)

ray.shutdown()
