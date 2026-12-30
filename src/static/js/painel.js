// Painel provisório: confere o login e permite sair.

async function carregarPerfil() {
  const resposta = await fetch("/api/perfil");
  if (!resposta.ok) {
    // Não está logada: volta para o login.
    window.location.href = "/login";
    return;
  }
  const dados = await resposta.json();
  document.getElementById("saudacao").textContent = "Olá, " + dados.nome + "!";
}

document.getElementById("sair").addEventListener("click", async () => {
  await chamarApi("/api/logout");
  window.location.href = "/login";
});

carregarPerfil();
