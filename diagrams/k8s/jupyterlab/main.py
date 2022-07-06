from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, Pod, ReplicaSet
from diagrams.k8s.network import Service

with Diagram('Service Architecture', filename='ns_jupyterlab'):

    with Cluster('namespace: jupyterlab'):
        service     = Service('')
        deployment  = Deployment('')
        rs          = ReplicaSet('')
        pod         = Pod('')

    service >> deployment >> rs >> pod
