# Segurança da Informação: Análise de Ameaças (Ransomware e Keylogger) e Medidas de Defesa

Este documento apresenta uma visão geral sobre duas ameaças relevantes no cenário atual de segurança da informação — **Ransomware** e **Keylogger** — além das principais medidas defensivas utilizadas para mitigar seus riscos.

---

## 1. Cenário das Ameaças

### Ransomware
O **ransomware** é uma categoria de malware projetada para restringir o acesso a sistemas ou dados, geralmente por meio de criptografia não autorizada de arquivos, exigindo um pagamento ("resgate") para a suposta restauração do acesso.

**Principais impactos:**
- **Indisponibilidade operacional:** Paralisação de serviços críticos, sistemas corporativos e estações de trabalho.
- **Perda ou comprometimento de dados:** Risco de perda definitiva de informações caso não existam cópias de segurança íntegras e isoladas.
- **Extorsão dupla:** Além da indisponibilidade, incidentes modernos frequentemente envolvem exfiltração prévia de dados sensíveis sob ameaça de divulgação pública.

### Keylogger
O **keylogger** (registrador de teclas) é um tipo de software ou dispositivo de monitoramento que captura e registra as teclas pressionadas pelo usuário, muitas vezes sem o seu conhecimento ou consentimento.

**Principais impactos:**
- **Roubo de credenciais:** Captura de senhas de acesso a sistemas corporativos, e-mails, serviços bancários e plataformas em nuvem.
- **Exposição de informações sensíveis:** Vazamento de comunicações privadas, dados pessoais, propriedade intelectual e informações financeiras.
- **Movimentação lateral:** Credenciais obtidas em uma estação comprometida podem ser utilizadas para ampliar o acesso dentro de uma rede.

---

## 2. Medidas de Segurança e Mitigação de Riscos

A proteção eficaz contra ameaças como ransomware e keyloggers exige uma abordagem de **defesa em profundidade**, combinando controles técnicos, processos e conscientização.

### Antivírus e EDR (Endpoint Detection and Response)
- Utilizar soluções de proteção de endpoints atualizadas, com detecção baseada em assinaturas e análise comportamental (heurística).
- Monitorar comportamentos anômalos, como alterações em massa no sistema de arquivos, processos desconhecidos tentando capturar eventos de entrada ou execução a partir de diretórios temporários.

### Firewall e Segmentação de Rede
- Configurar firewalls de host e de perímetro para bloquear conexões de saída não autorizadas, dificultando a comunicação com servidores externos de comando e controle (C2) ou a exfiltração de dados.
- Aplicar segmentação de rede para limitar a propagação lateral de incidentes entre diferentes setores ou ambientes.

### Sandboxing e Controle de Execução
- Executar arquivos suspeitos, anexos desconhecidos ou aplicações não confiáveis em ambientes isolados (**sandbox**), impedindo que eventuais comportamentos maliciosos afetem o sistema principal.
- Adotar listas de permissão de aplicações (*Application Allowlisting*) e restringir a execução de scripts não assinados.

### Estratégia de Backups (Regra 3-2-1)
- Manter pelo menos **3 cópias** dos dados importantes, em **2 mídias diferentes**, sendo **1 cópia offline ou imutável** (isolada da rede principal).
- Testar periodicamente a restauração dos backups para garantir sua integridade e eficácia em caso de incidente.

### Gestão de Acessos e Autenticação Multifator (MFA)
- Aplicar o **princípio do menor privilégio**, evitando que usuários utilizem contas administrativas para tarefas rotineiras.
- Habilitar **Autenticação Multifator (MFA)** em todos os serviços críticos; mesmo que uma senha seja capturada por um keylogger, o segundo fator reduz significativamente o risco de acesso indevido.

### Atualização Contínua (Patch Management)
- Manter sistemas operacionais, navegadores e softwares sempre atualizados para corrigir vulnerabilidades conhecidas que possam ser exploradas como vetor inicial de infecção.

### Conscientização do Usuário
- Promover treinamentos contínuos sobre engenharia social e **phishing**, principal vetor de entrada para malwares.
- Orientar usuários a verificar remetentes, evitar o download de anexos não solicitados e reportar imediatamente qualquer comportamento anormal na estação de trabalho.
