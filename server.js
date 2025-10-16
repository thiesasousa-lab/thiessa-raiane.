// Importe as bibliotecas necessárias
const express = require('express');
const bodyParser = require('body-parser');

// Crie a aplicação Express
const app = express();
const port = 3000; // Ou qualquer porta que você preferir

// Configure o body-parser para analisar os dados do formulário
app.use(bodyParser.urlencoded({ extended: true }));

// Rota para a página principal
// Isso irá servir o seu arquivo 'index.html'
app.get('/', (req, res) => {
    res.sendFile(__dirname + '/index.html');
});

// Rota para receber os dados do formulário de cadastro
app.post('/cadastro', (req, res) => {
    // Extraia os dados do corpo da requisição (req.body)
    const { nome, email, senha } = req.body;

    // A partir daqui, você pode adicionar a lógica de validação e armazenamento
    // Por exemplo, validar o e-mail, fazer o hash da senha, e salvar no banco de dados
    
    // Exemplo: mostre os dados recebidos no console
    console.log('Dados do formulário recebidos:');
    console.log('Nome:', nome);
    console.log('Email:', email);
    console.log('Senha:', senha);

    // Envie uma resposta ao usuário
    res.send('Cadastro recebido com sucesso! Verifique o console do servidor para ver os dados.');
});

// Inicie o servidor
app.listen(port, () => {
    console.log(`Servidor rodando em http://localhost:${port}`);
});