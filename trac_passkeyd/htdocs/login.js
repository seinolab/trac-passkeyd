"use strict";

document.addEventListener("DOMContentLoaded", () => {
    let pending = false;

    document.addEventListener("click", async (event) => {
      const login = event.target.closest("a[href]");
      if (!login) return;

      const url = new URL(login.href);
      if (url.origin !== location.origin) return;
      if (!url.pathname.endsWith("/login")) return;

      event.preventDefault()

      if (pending) return;
      pending = true;

      try {
            if (!window.PublicKeyCredential?.parseRequestOptionsFromJSON) {
                throw new Error(
                    "This browser does not support passkeys."
                );
            }

            const url = new URL(login.href);
            const startUrl = new URL(url);
            startUrl.pathname += "/start";

            const start = await fetch(startUrl, {
                method: "POST",
                cache: "no-store",
            });

            if (!start.ok) {
                throw new Error(
                    `Could not start sign-in (${start.status}).`
                );
            }

            const { id, options } = await start.json();

            const publicKey =
                PublicKeyCredential.parseRequestOptionsFromJSON(
                    options.publicKey
                );

            const credential =
                await navigator.credentials.get({ publicKey });

            const form = document.createElement("form");
            form.method = "POST";
            form.action = url.href;
            form.hidden = true;

            for (const [name, value] of Object.entries({
                id,
                assertion: JSON.stringify(credential.toJSON()),
            })) {
                const input = document.createElement("input");
                input.type = "hidden";
                input.name = name;
                input.value = value;
                form.appendChild(input);
            }

            document.body.appendChild(form);
            form.submit();

        } catch (error) {
            if (error.name !== "NotAllowedError") {
                console.error(error);
                alert(error.message);
            }

            pending = false;
        }
    });
});
