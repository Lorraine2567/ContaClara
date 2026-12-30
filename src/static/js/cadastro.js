// Tela de cadastro

ligarFormulario("formulario", async (campos) => {
  const senha = campos.get("senha");

  // A confirmação de senha é conferida aqui, antes de chamar a API.
  if (senha !== campos.get("confirmar")) {
    mostrarMensagem("As senhas não são iguais.", "erro");
    return;
  }

  const { resposta, dados } = await chamarApi("/api/cadastro", {
    nome: campos.get("nome"),
    email: campos.get("email"),
    senha: senha,
  });

  if (resposta.ok) {
    window.location.href = "/login?conta=criada";
  } else {
    mostrarMensagem(dados.mensagem || "Não foi possível criar a conta.", "erro");
  }
});
