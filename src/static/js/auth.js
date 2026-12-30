// Funções compartilhadas pelas telas de acesso.

// Envia dados em JSON para a API e devolve { resposta, dados }.
async function chamarApi(url, corpo) {
  const resposta = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(corpo || {}),
  });
  const dados = await resposta.json().catch(() => ({}));
  return { resposta, dados };
}

// Mostra uma mensagem na caixinha da tela. tipo: "erro" ou "ok".
function mostrarMensagem(texto, tipo) {
  const caixa = document.getElementById("mensagem");
  caixa.textContent = texto;
  caixa.className = "msg " + tipo;
}

// Liga o formulário: valida, chama a API e trata o resultado.
function ligarFormulario(idFormulario, funcao) {
  const formulario = document.getElementById(idFormulario);
  const botao = formulario.querySelector("button");
  formulario.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    botao.disabled = true;
    try {
      await funcao(new FormData(formulario));
    } catch (erro) {
      mostrarMensagem("Não foi possível falar com o servidor. Tente de novo.", "erro");
    } finally {
      botao.disabled = false;
    }
  });
}
