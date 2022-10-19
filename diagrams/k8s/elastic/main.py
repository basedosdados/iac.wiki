from diagrams import Cluster, Diagram
from diagrams.k8s.compute import DaemonSet, Pod, ReplicaSet, StatefulSet
from diagrams.k8s.network import Service
from diagrams.k8s.storage import PersistentVolume, PersistentVolumeClaim, StorageClass

with Diagram("Stateful Architecture", filename='ns_elastic'):

    with Cluster("namespace: elastic"):
        pods_elasticsearch              = [Pod("elasticsearch-0"), Pod("elasticsearch-1")]
        pods_filebeat                   = [Pod("filebeat-0"), Pod("filebeat-1")]
        pod_kibana                      = Pod("kibana")
        pod_logstash                    = Pod("logstash")

        svcs_elasticsearch              = [Service("elasticsearch"), Service("elasticsearch_headless")]
        svc_kibana                      = Service("kibana")
        svcs_logstash                   = [Service("logstash"), Service("logstash_headless")]

        ds_filebeat                     = DaemonSet("filebeat")
        deployment_kibana               = Deployment("kibana")
        rs_kibana                       = ReplicaSet("kibana")

        sts_elasticsearch               = StatefulSet("elasticsearch")
        sts_logstash                    = StatefulSet("logstash")

    #     svc = Service("svc")
    #     sts = StatefulSet("sts")

    #     apps = []
    #     for _ in range(3):
    #         pod = Pod("pod")
    #         pvc = PersistentVolumeClaim("pvc")
    #         pod - sts - pvc
    #         apps.append(svc >> pod >> pvc)

    # apps << PersistentVolume("pv") << StorageClass("sc")
