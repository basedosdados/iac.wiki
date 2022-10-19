from diagrams import Cluster, Diagram
from diagrams.k8s.compute import Pod, StatefulSet
from diagrams.k8s.podconfig import Secret

with Diagram('Service Architecture', filename='ns_tailscale'):

    with Cluster('namespace: tailscale'):

        pod = Pod('tailscale-tailscale-relay')
        sts = StatefulSet('tailscale-tailscale-relay')
        secrets = [
            Secret('default-token'),
            Secret('sh.helm.release.v1.tailscale.v1'),
            Secret('tailscale-relay-state'),
            Secret('tailscale-relay-token'),
            Secret('tailscale-tailscale-relay-config')
        ]