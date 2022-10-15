### prefect_agents

Atualmente possuímos cinco agentes do prefect, cada um representando um projeto do GCP. Sendo eles:

* basedosdados
* basedosdados-dev
* basedosdados-dev-gcp-vertex
* basedosdados-perguntas
* basedosdados-projetos

Dentre eles, o mais peculiar é o `basedosdados-dev-gcp-vertex`. Este agente executará os fluxos de dados utilizando o cliente do prefeco serviço nomeado [Vertex AI](https://cloud.google.com/vertex-ai) do GCP. Esta configuração em específico é devido ao bloqueio no acesso aos servidores FTP onde o cliente não esteja identificado com um IP nacional, aplicado pelo ?.

 helm repo add 