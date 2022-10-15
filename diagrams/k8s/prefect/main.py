from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Deployment, Pod, ReplicaSet
from diagrams.k8s.podconfig import Secret
from diagrams.k8s.network import Service


with Diagram('Service Architecture', filename='ns_prefect'):

    with Cluster('namespace: prefect'):

        deployments = [
            Deployment('dbt-rpc-dev'),
            Deployment('dbt-rpc-prod'),
            Deployment('prefect-agent'),
            Deployment('prefect-apollo'),
            Deployment('prefect-graphql'),
            Deployment('prefect-hasura'),
            Deployment('prefect-towel'),
            Deployment('prefect-ui')
        ]

        pods = [
            Pod('dbt-rpc-dev'),
            Pod('dbt-rpc-prod'),
            Pod('prefect-agent'),
            Pod('prefect-apollo-0'),
            Pod('prefect-apollo-1'),
            Pod('prefect-graphql-0'),
            Pod('prefect-graphql-1'),
            Pod('prefect-hasura'),
            Pod('prefect-towel'),
            Pod('prefect-ui')
        ]

        replica_sets = [
            ReplicaSet('dbt-rpc-dev'),
            ReplicaSet('dbt-rpc-prod'),
            ReplicaSet('prefect-agent'),
            ReplicaSet('prefect-apollo'),
            ReplicaSet('prefect-graphql'),
            ReplicaSet('prefect-hasura'),
            ReplicaSet('prefect-towel'),
            ReplicaSet('prefect-ui')
        ]

        secrets = [
            Secret('credentials-dev'),
            Secret('credentials-prod'),
            Secret('default-token'),
            Secret('gcp-credentials'),
            Secret('gcp-sa'),
            Secret('postgresql-password'),
            Secret('prefect-serviceaccount-token'),
            Secret('sh.helm.release.v1.prefect.v1'),
            Secret('sh.helm.release.v1.prefect.v2'),
            Secret('sh.helm.release.v1.prefect.v3'),
            Secret('vault-credentials')
        ]

        services = [
            Service('cloud-sql-proxy'),
            Service('dbt-rpc-prod'),
            Service('dbt-rpc-dev'),
            Service('prefect-ui'),
            Service('prefect-hasura'),
            Service('prefect-graphql'),
            Service('prefect-apollo')
        ]
