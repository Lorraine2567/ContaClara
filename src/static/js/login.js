// Tela de login

// Se veio do cadastro, avisa que a conta foi criada.
if (new URLSearchParams(location.search).get("conta") === "criada") {
  mostrarMensagem("Conta criada! Entre com seu e-mail e senha.", "ok");
}

ligarFormulario("formulario", async (campos) => {
  const { resposta, dados } = await chamarApi("/api/login", {
    email: campos.get("email"),
    senha: campos.get("senha"),
  });
  if (resposta.ok) {
    window.location.href = "/painel";
  } else {
    mostrarMensagem(dados.mensagem || "Não foi possível entrar.", "erro");
  }
});
