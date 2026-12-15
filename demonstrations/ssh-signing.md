# Disposable OpenSSH signing exercise

This demonstrates message signing and tamper detection, not encrypted transport or file encryption. Requires OpenSSH with ssh-keygen -Y support. Use an isolated local temporary directory. Never publish the generated keys or their directory.

```sh
demo_dir=$(mktemp -d)
ssh-keygen -q -t ed25519 -N '' -C 'synthetic-signing-demo' -f "$demo_dir/key"
printf 'Original synthetic message\n' > "$demo_dir/message.txt"
printf 'synthetic-owner %s\n' "$(cat "$demo_dir/key.pub")" > "$demo_dir/allowed_signers"
ssh-keygen -Y sign -f "$demo_dir/key" -n portfolio-demo "$demo_dir/message.txt"
ssh-keygen -Y verify -f "$demo_dir/allowed_signers" -I synthetic-owner -n portfolio-demo -s "$demo_dir/message.txt.sig" < "$demo_dir/message.txt"
printf 'Modified synthetic message\n' > "$demo_dir/modified.txt"
if ssh-keygen -Y verify -f "$demo_dir/allowed_signers" -I synthetic-owner -n portfolio-demo -s "$demo_dir/message.txt.sig" < "$demo_dir/modified.txt"; then
  echo 'FAIL: modified message accepted'; exit 1
else
  echo 'PASS: modified message rejected'
fi
```

Expected: original verification succeeds; modified verification fails. Delete the disposable directory after checking its path. The empty passphrase is only for this temporary local fixture. Use appropriate key protection for real authentication. No private-key content needs to be displayed.

Reference: [OpenSSH ssh-keygen manual](https://man.openbsd.org/ssh-keygen).
