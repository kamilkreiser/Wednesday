import sys, subprocess, pathlib
Q='/private/tmp/qa-pc-6eef74'; H='c5aba93db422445af036387e7ad9a30c516a6482'
E='crates/coagent-daemon/src/engine.rs'; T='crates/coagent-relay/src/tls.rs'
M = {
 'm1': [(E, 'format!("pin:{}", pin.to_lowercase())', '"pin:".to_string()')],
 'm2': [(E, '        self.gen += 1;\n        let tx = link::spawn_mailbox(conn, self.gen, self.mb_tx.clone());\n        self.pend = Some(Pend {\n            role: PairingRole::Joiner,',
             '        let _ = std::fs::write(self.cfg.data_dir.join("session.json"), format!("{{\\"relays\\":[{{\\"url\\":\\"{relay_url}\\",\\"pin\\":\\"{pin}\\"}}]}}"));\n        self.gen += 1;\n        let tx = link::spawn_mailbox(conn, self.gen, self.mb_tx.clone());\n        self.pend = Some(Pend {\n            role: PairingRole::Joiner,')],
 'm3': [(T, '    ) -> Result<HandshakeSignatureValid, rustls::Error> {\n        verify_tls12_signature(\n            message,\n            cert,\n            dss,\n            &self.provider.signature_verification_algorithms,\n        )\n    }\n    fn verify_tls13_signature(\n        &self,\n        message: &[u8],\n        cert: &CertificateDer<\'_>,\n        dss: &DigitallySignedStruct,\n    ) -> Result<HandshakeSignatureValid, rustls::Error> {\n        verify_tls13_signature(\n            message,\n            cert,\n            dss,\n            &self.provider.signature_verification_algorithms,\n        )\n    }\n    fn supported_verify_schemes(&self) -> Vec<SignatureScheme> {\n        self.provider\n            .signature_verification_algorithms\n            .supported_schemes()\n    }\n}\n\n/// Lane PAIR-CODE: a client TLS config',
             '    ) -> Result<HandshakeSignatureValid, rustls::Error> {\n        let _ = (message, cert, dss);\n        Ok(HandshakeSignatureValid::assertion())\n    }\n    fn verify_tls13_signature(\n        &self,\n        message: &[u8],\n        cert: &CertificateDer<\'_>,\n        dss: &DigitallySignedStruct,\n    ) -> Result<HandshakeSignatureValid, rustls::Error> {\n        let _ = (message, cert, dss);\n        Ok(HandshakeSignatureValid::assertion())\n    }\n    fn supported_verify_schemes(&self) -> Vec<SignatureScheme> {\n        self.provider\n            .signature_verification_algorithms\n            .supported_schemes()\n    }\n}\n\n/// Lane PAIR-CODE: a client TLS config')],
 'm4': [(E, 'let parsed = if cfg!(coagent_red = "code_parsed_after_connect") {', 'let parsed = if true {')],
 'm5': [(E, 'if cfg!(coagent_red = "code_words_logged") {', 'if true {')],
 'm6': [(E, '&FirstContact::Link(secret.clone()),', '&FirstContact::Code(coagent_crypto::pake::ShortCode::generate(1).unwrap()),')],
 'm7': [(E, '            mailbox: np.to_string(),\n        };\n        let (pairing, first) = match Pairing::start(', '            mailbox: hex::encode(_mailbox),\n        };\n        let (pairing, first) = match Pairing::start(')],
 'm8': [(E, 'relay: code_ctx_relay(&relays[0].pin),', 'relay: code_ctx_relay(&relays[0].url),'), (E, 'relay: code_ctx_relay(&pin),', 'relay: code_ctx_relay(relay_url),')],
}
for name in sys.argv[1:]:
    d = pathlib.Path(f'{Q}/{name}'); d.mkdir()
    a = subprocess.run(['git','-C',f'{Q}/gho','archive',H], capture_output=True, check=True).stdout
    subprocess.run(['tar','-x','-C',str(d)], input=a, check=True)
    for f, old, new in M[name]:
        p = d / f; s = p.read_text(); n = s.count(old)
        assert n == 1, f'{name}: {f}: anchor occurs {n} times'
        p.write_text(s.replace(old, new))
    print(name, 'made')
