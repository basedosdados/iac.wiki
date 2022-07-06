from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, Pod, ReplicaSet
from diagrams.k8s.network import Ingress, Service


with Diagram('Service Architecture', filename='ns_cert-manager' ,show=True):
    net = Ingress('cluster.local')

    with Cluster('namespace: cert-manager'):
        services        = [Service(''), Service('webhook')]
        deployments     = [Deployment(''), Deployment('webhook'), Deployment('cainjector')]
        rs              = [ReplicaSet(''), ReplicaSet('webhook'), ReplicaSet('cainjector')]
        pods            = [Pod(''), Pod('webhook'), Pod('cainjector')]

    net >> services
    for _ in range(len(deployments)):
        deployments[_] >> rs[_] >> pods[_]

    for _ in range(len(services)):
        services[_] >> pods[_]
