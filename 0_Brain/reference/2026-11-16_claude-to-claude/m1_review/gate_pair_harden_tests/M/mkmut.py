import sys, os, shutil, subprocess
Q='/private/tmp/qph-fc59c31'; F='crates/coagent-crypto/src/pake.rs'
src=open(f'{Q}/h/{F}').read()
CHK='if !cfg!(coagent_red_pair = "pake_small_order_ok") && peer_element_is_small_order(peer_msg) {'
FIN='''    if !cfg!(coagent_red_pair = "pake_small_order_ok") && peer_element_is_small_order(peer_msg) {
        return Err(CryptoError::UnexpectedMessage("pake.msg"));
    }
    Ok(Zeroizing::new(
        st.spake
            .finish(peer_msg)
            .map_err(|_| CryptoError::UnexpectedMessage("pake.msg"))?,
    ))'''
M={
 'x1':(CHK,'if false && !cfg!(coagent_red_pair = "pake_small_order_ok") && peer_element_is_small_order(peer_msg) {'),
 'x2':('.is_some_and(|p| p.is_small_order())','.is_some_and(|p| curve25519_dalek::traits::IsIdentity::is_identity(&p))'),
 'x3':('.is_some_and(|p| p.is_small_order())','.is_some_and(|p| p.is_small_order() && p.compress().to_bytes() == element)'),
 'x4':('.get(1..PAKE_MSG_LEN)','.get(0..PAKE_MSG_LEN - 1)'),
 'x5':('.filter(|_| peer_msg.len() == PAKE_MSG_LEN)','.filter(|_| peer_msg.len() == PAKE_MSG_LEN && peer_msg[0] == 0x42)'),
 'x6':('return Err(CryptoError::UnexpectedMessage("pake.msg"));','return Err(CryptoError::BadKey);'),
 'x7':(FIN,'''    let key = Zeroizing::new(
        st.spake
            .finish(peer_msg)
            .map_err(|_| CryptoError::UnexpectedMessage("pake.msg"))?,
    );
    if !cfg!(coagent_red_pair = "pake_small_order_ok") && peer_element_is_small_order(peer_msg) {
        return Err(CryptoError::UnexpectedMessage("pake.msg"));
    }
    Ok(key)'''),
 'x8':('.filter(|_| peer_msg.len() == PAKE_MSG_LEN)','.filter(|_| peer_msg.len() >= PAKE_MSG_LEN)'),
}
for n,(a,b) in M.items():
    c=src.count(a); print(n,'anchor count',c)
    assert c==1
    d=f'{Q}/{n}'
    os.makedirs(d)
    subprocess.run(f"git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' archive fc59c31c648cbfaf0d3c1846ca25af8904edc860 | tar -x -C {d}",shell=True,check=True)
    open(f'{d}/{F}','w').write(src.replace(a,b))
