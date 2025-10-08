# MVP_Summit_Sistema_Hospitalar
Este projeto foi feito como uma ideia sobre um problema pessoal em que passei ao trabalhar na aréa de engenharia clinica.
Logo o criei para suprir e completar a falta de algo do genero.

Ideia do projeto:  
  > Basicamente seria a integração entre os sistemas e os equipamentos médicos.
   >Monitorar equipamentos de diversos setores, a distancia e em tempo real.(principalmente Monitores, bombas de infusao, ventiladores, equipamentos que estão "instalados" ao paciente).  

Como isso pode ser util:  
  > Diminui o atraso a respostas a emergências, menor risco de erro humano, maior controle na manutenção dos equipamentos.

Como esta sendo feito: 
  >Este é apenas um MVP da ideia em si, mas em resumo, foi utilizado gateways de borda para receber o sinal
  > ao Receber ele envia(envio feito em .json) para o servidor Central,(A API que cria e ja envia os dados para o banco de dados-SQlite)
  >Dashboard WEB, mostra em tempo real os sinais dos dispositivos conectados, dessa forma visualmente da pra analisar de forma intuitiva equipamentos com defeitos, ou mal funcionamento e acompanhar o desempenho geral do mesmo.  


OBS: 
 - No momento atual, o teste do mvp, esta sendo simulado, com o arquivo em  .py chamado "simular_pis", ele simula o envio de dados, para o sistema , como um raspberry pi faria(vale dizer que ele esta simulando o envio como se fosse de ate 3 microocontroladores diferentes)

 -Futuramente a ideia é comprar o Raspbery Pi e tornar a simulação, um pouco mais real

 
Melhorias e ideias: 
 -Quero desenvolver melhor a parte do dasbhoard,  deixar o design mais agradavel E tornar isto um codigo mais facil de executar! 

 -Fazer um mapa do hospital e marcações de onde vem cada sinal, mapeando fica mais facil de realizar a manutenção mais rapido ainda 

 -Criar uma especie de Crud, onde o nome de cada sinal(equipamento) o usuario conseguiria editar, para tornar o reconhecimento mais facil
 > exemplo:  Monitor_UTI_B 
 
 -Criar um Calendario onde o usuario consiga marcar e adicionar alarmes, sobre as datas das manutenções de determinado equipamento
(não é um sistema "necessario" mas fica como complemento pro todo)

 -Controle de OS futuramente, como experiencia pessoal o software de controle de Ordens de Serviços(que são basicamente as reclamçoes e  pedidos de manutenção do hospital para os tecnicos da engenharia clinica), eles são mal feitos e causam muita perda de tempo para os tecnicos, dificultando o atendimento ao hospital. ( seria o mesmo caso do calendario, não é necessario, mas pode se tornar um a mais).

 -Alerta para cada tipo de sinal, dar a opção de configuração para o usuario conseguir definir um alerta ao receber determinado sinal ou ate uma "faixa" do mesmo
>exemplo: Definir para o sistema emitir um alerta do monitor2_UTi_B quando o sinal Batimento Atingir 80bpm ou mais. 

Em um sistema real:
   -  Usaríamos HTTPS (criptografia).
    Colocaríamos autenticação (token, login, ou chaves para cada dispositivo).
    Talvez um firewall ou VPN se for dentro de hospital.na 
    Então, para fins de projeto e demonstração, isso não é um problema — mas é bom mencionar
>Implementar autenticação e criptografia nos endpoints da API para garantir segurança dos dados hospitalares sensíveis.

---------------


o que são gateways de borda(?): 
 -Atuam basicamente como interpretes, recebem o sinal do equipamento e traduzem para um formato digital padronizado.
 -Pode se conectar via Ethernet, USB232, ou Wi-fi. 
   Foi escolhido o Raspberry Pi para o trabalho. 
    Pela falta de verba para o projeto, optamos pela versão mais simples e barata do raspberry pi. A ideia é mostrar apenas que é sim possivel realizar esta automação ao usa-lo(vale deixar claro que para um projeto real, seria necessario um maior investimento em equipamentos).


entendendo o funcionamento melhor: 

    
    começa com simulador
    api cria banco e ja salva dados, ela mesmo pega os dados na url que o simulador fez os enviando.  
    dashboard, manda requisição dos dados para a api, o cors permite acessar e pedir os dados, api ja envia os ultimos 10 registros para ele e feito.  a cada 5 segundos ele pede de novo para a API.  

