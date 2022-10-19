from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, Pod, ReplicaSet
from diagrams.k8s.network import Ingress, Service


with Diagram('Service Architecture', filename='ns_cert-manager'):
    net = Ingress('cluster.local')

    with Cluster('namespace: cert-manager'):
        deployments     = [Deployment('cert-manager'), Deployment('cert-manager-webhook'), Deployment('cert-manager-cainjector')]
        pods            = [Pod('cert-manager'), Pod('cert-manager-webhook'), Pod('cert-manager-cainjector')]
        replica_sets    = [ReplicaSet('cert-manager'), ReplicaSet('cert-manager-webhook'), ReplicaSet('cert-manager-cainjector')]
        services        = [Service('cert-manager'), Service('cert-manager-webhook')]

    net >> services
    for _ in range(len(deployments)):
        deployments[_] >> replica_sets[_] >> pods[_]

    for _ in range(len(services)):
        services[_] >> pods[_]
