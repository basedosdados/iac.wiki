from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, Pod, ReplicaSet, StatefulSet
from diagrams.k8s.podconfig import Secret
from diagrams.k8s.network import Service

with Diagram('Service Architecture', filename='ns_vault'):

    with Cluster('namespace: vault'):

        deployment = Deployment('vault-agent-injector')
        pods = [
            Pod('vault-0'),
            Pod('vault-agent-injector')
        ]
        replicaset = ReplicaSet('vault-agent-injector')
        secrets = [
            Secret('default-token'),
            Secret('kms-creds'),
            Secret('letsencrypt-production'),
            Secret('sh.helm.release.v1.vault.v1'),
            Secret('sh.helm.release.v1.vault.v2'),
            Secret('sh.helm.release.v1.vault.v3'),
            Secret('vault-agent-injector-token'),
            Secret('vault-tls'),
            Secret('vault-token')
        ]
        services = [
            Service('vault'),
            Service('vault-agent-injector'),
            Service('vault-internal'),
            Service('vault-ui')
        ]
        state_ful_set = StatefulSet('vault')
