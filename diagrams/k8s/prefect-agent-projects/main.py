from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, Pod, ReplicaSet
from diagrams.k8s.podconfig import Secret
from diagrams.k8s.network import Service

with Diagram('Service Architecture', filename='ns_prefect-agent-projects'):

    with Cluster('namespace: prefect-agent-basedosdados'):

        deployments = [
            Deployment('dbt-rpc-dev'),
            Deployment('dbt-rpc-prod'),
            Deployment('prefect-agent')
        ]

        pods = [
            Pod('dbt-rpc-dev'),
            Pod('dbt-rpc-prod'),
            Pod('prefect-agent')
        ]

        replica_sets = [
            ReplicaSet('dbt-rpc-dev'),
            ReplicaSet('dbt-rpc-prod'),
            ReplicaSet('prefect-agent')
        ]

        secrets = [
            Secret('credentials-dev'),
            Secret('credentials-prod'),
            Secret('default-token'),
            Secret('gcp-credentials'),
            Secret('gcp-sa'),
            Secret('prefect-agent-token'),
            Secret('sh.helm.release.v1.prefect-agent.v1'),
            Secret('sh.helm.release.v1.prefect-agent.v2'),
            Secret('vault-credentials')
        ]

        services = [
            Service('dbt-rpc-dev'),
            Service('dbt-rpc-prod')
        ]
