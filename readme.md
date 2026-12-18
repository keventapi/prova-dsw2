1 E)
apesar de nem uma coluna ser alterada, é criado uma regra logica entre o banco de dados e a aplicação, que barra escritas que desobedeçam essas regras, assim como os valores antigos, as migrations servem para manter a consistencia historica com esses novos validadores, como constraints logicas do proprio ORM

2 E)
ele serve para evitar que requisições feitas por outros sites consigam ter efeito no dominimo, por exemplo, criar uma form em um site "x.com" e ele conseguir dar requisições post para o site "y.com"

4 F)
por segurança, cliques acidentais ou redirects maliciosos, o POST é uma forma muito mais segura contra acidentes e também pois ele consegue ter o beneficio do CSFR token

5 H)
pois as rotas poderiam ainda ser acessadas, esconder as rotas não é controle de autorização, pois desde que descubram a rota é possivel acessar elas
esse é o seu id de sessão, onde fica salvo alguns dados que variam, onde eles ficam depende da engine que esta sendo utilizado, mas normalmente fica ou em cache ou no banco de dados, ele guarda diversos tipos de dados, como autenticação, e dados dinamicos do site, por exemplo, ultimos itens vistos
