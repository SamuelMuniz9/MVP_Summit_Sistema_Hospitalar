#  MVP Summit: Sistema de Monitoramento Hospitalar IoT

Projeto focado na integração entre equipamentos médicos e sistemas de monitoramento centralizado, otimizando o tempo de resposta a emergências e o controle de manutenção preventiva/corretiva em ambientes hospitalares críticos.

O sistema nasceu da minha experiência prática de 10 meses em Engenharia Clínica, onde identifiquei a necessidade de centralizar a telemetria de dispositivos que estão diretamente conectados aos pacientes (como monitores multiparamétricos, bombas de infusão e ventiladores mecânicos).

---

##  Objetivo do Projeto
Desenvolver um MVP para a coleta de dados de dispositivos médicos em tempo real, permitindo a visualização intuitiva, redução do risco de erro humano e agilidade no atendimento de alertas em UTIs e Centros Cirúrgicos.

---

##  Status de Desenvolvimento & Arquitetura Alvo

O projeto está sendo construído de forma modular e encontra-se na seguinte fase:

* **Camada de Captura (Concluída):** O motor de simulação e processamento de dados de borda (*Edge Gateway*) está totalmente funcional em **Python**. Ele simula o comportamento de múltiplos microcontroladores (como um Raspberry Pi faria) enviando payloads em formato JSON.
* **Camada de Persistência & API (Em Progresso):** Atualmente utilizando SQLite para validação rápida local. A arquitetura alvo está em fase de migração para um back-end corporativo em **Java 17 + Spring Boot 3** e banco de dados **PostgreSQL** para garantir escalabilidade e alta disponibilidade.
* **Interface Visual (Em Progresso):** Dashboard web estruturado para exibir os últimos registros coletados através de requisições assíncronas. O objetivo final do roadmap inclui a integração de **WebSockets** (via Angular) para telemetria em tempo real sem a necessidade de *polling*.

---

## Fluxo de Funcionamento Atual

1. **Simulador (`simular_pis.py`):** Gera e transmite os dados simulados de até 3 microcontroladores hospitalares simultaneamente.
2. **API Local:** Consome e processa os dados estruturados em JSON, salvando-os no banco de dados.
3. **Dashboard:** Realiza requisições periódicas via CORS para ler e plotar graficamente os últimos 10 registros de telemetria a cada 5 segundos.

---

##  Considerações de Segurança (Diretrizes para Produção)

*Por se tratar de um ambiente regulamentado e com dados sensíveis (LGPD), a arquitetura final do projeto prevê a implementação das seguintes camadas de segurança:*
* **Criptografia:** Utilização de protocolo HTTPS/TLS para blindar a comunicação entre os gateways e o servidor.
* **Autenticação:** Controle de acesso baseado em chaves e tokens (JWT via Spring Security) para validar a identidade de cada dispositivo na rede.
* **Segurança de Rede:** Isolamento do tráfego através de redes dedicadas (VLANs), Firewalls restritivos e túneis VPN dentro da infraestrutura do hospital.

---

## 📈 Roadmap de Evolução (Próximos Passos)
- [x] Criação do simulador de borda multi-dispositivos em Python.
- [ ] Conclusão da API REST em Java / Spring Boot 3 para substituição do core atual.
- [ ] Migração do banco de dados para PostgreSQL.
- [ ] Implementação de um mapa interativo do hospital para geolocalização visual dos alertas.
- [ ] Sistema de alertas configurável (Ex: emitir aviso visual se o batimento cardíaco ultrapassar 80 BPM).
- [ ] Módulo integrado para abertura automática de Ordens de Serviço (OS) baseado em falhas do equipamento.

---
Desenvolvido por **Samuel Muniz** — [Conecte-se comigo no LinkedIn!](https://www.linkedin.com/in/seu-usuario-aqui)
