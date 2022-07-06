from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, ReplicaSet, Pod
from diagrams.k8s.network import Service


with Diagram('Service Architecture', filename='ns_nginx'):

    with Cluster('namespace: nginx'):
        svcs        = [Service('controller'), Service('controller-admission')]
        deployment  = Deployment('')
        rs          = ReplicaSet('')
        pod         = Pod('')

    svcs >> deployment >> rs >> pod
