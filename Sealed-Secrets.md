## Atualização e Criação de Secrets

### Via `kubectl`

Para mudar ou criar uma secret no Agente do Kubernetes é preciso seguir os seguintes passos:

#### 1. Encode a nova secret em base64:  
Recomendamos usar o [Base64Encode](https://www.base64encode.org/)  
**Exemplo:**
![image](https://github.com/user-attachments/assets/ab7c9dc0-c0bf-4c1f-9803-a7d2833d6808)

#### 2. Crie um arquivo `secret_0X.yaml`:  
Crie o arquivo na pasta correspondente ao ambiente que quer modificar.
**Exemplo:** atualizar uma secret **no ambiente de desenvolvimento do site, o path para a criação do arquivo**: `k8s/website/django/development`.  
Se o arquivo a ser substituído chama-se `secret-01_sealed.yaml`, então o arquivo temporário deverá ser `secret_01.yaml`.
**Use o template a seguir no arquivo temporário:**

```
apiVersion: v1
kind: Secret
metadata:
  name: gcp-credentials
  namespace: prefect-agent-basedosdados-perguntas
data:
  MOVIE_A: KUNG_FU_MANGA
  MOVIE_B: DESPICABLE_ME
```

**Mude** os valores de `metadata.name` e `metadata.namespace` para os que estão sendo utilizados no arquivo que será substituído(`secret-0X_sealed.yaml`).
Em **data** altere para a variável e o valor da(s) secret(s). **Exemplo:**
```
data:
  BASEDOSDADOS_SECRET: c2hhYmxhdXppbg==`
```

#### 3. Encode com kubeseal:

[Instale o kubeseal](https://github.com/bitnami-labs/sealed-secrets#installation)  

Navegue até a pasta onde foi criado o arquivo acima (no exemplo acima seria o path: `k8s/website/django/development`) e digite o seguinte comando no terminal:  

`kubeseal --format yaml < secret_0X.yaml > new-sealed-secrets.yaml`

Após o comando estar completo, o novo arquivo `new-sealed-secrets.yaml` será gerado com a variável agora encodada em `base64` + `kubeseal`. Espere o terminal rodar o comando por completo.

#### 4. Copie o arquivo .yaml onde a variável será atualizada

No exemplo acima estamos usando de referência o arquivo `secret-01_sealed.yaml`. **Copie e mude o nome** subindo uma unidade; por exemplo para `secret-02_sealed.yaml`. **MANTENHA** as variáveis previamente existentes.

#### 5. Valide a secret

No terminal rode o comando para validar a secret:  

```
cat secret-02_sealed.yaml | kubeseal --validate
```

**Caso não dê erro** siga para o próximo passo. Caso contrário, verifique o passo 2 em diante e refaça novamente os processos.

#### 6. Aplique a mudança e faça a validação no GCP

No terminal rode o comando para aplicação da mudança:

```
kubectl apply -f secret-02_sealed.yaml
```

**A saída de sucesso do comando vai estar escrito que foi configurado.**  
- Para que ocorra a mudança da secret antiga para a nova no GCP, o pod do ambiente deve ser atualizado para buscar os valores alterados.  
- Acesse no `GCP > Kubernetes > Secrets & ConfigMaps` e entre na secret do ambiente que foi modificado. No CloudShell utilize o `GET YAML` para poder ter os valores disponíveis no terminal. Copie o valor da secret que foi modificada e use o seguinte comando para verificar se está correto:
```echo <secret_value> | base64 -d```
- O retorno será o valor decodado de base64. Compare com o original e valide. Caso não esteja correto, repita o passo 6 e atualize novamente o pod.

#### 7. Pull Request

Faça o merge do arquivo final (no caso do exemplo usado acima, seria **somente o arquivo: `secret-02_sealed.yaml`**) para a `main` através de um Pull Request. Deve-se manter o repositrório atualizado para termos o histórico das modificações.