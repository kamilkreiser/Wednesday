# FOR RECORDS: azbridge service restart on the server VM (2026-11-30), with its gate

Records-ready text for the next OXPd records pass. It contains no brief number, no person's name and no card id. Every figure below was printed by a program in the seat's lane or by the gate.

## The restart

A read-only diagnosis found that azbridge on the server virtual machine `oxpd2-mock-vm-server` was running a process that had started about one second before the boot wrote its configuration file. That process held no connection. Following that diagnosis, an agent restarted the azbridge service on the VM once, at 08:23:23 UTC on 2026-11-30. The restart was one `az vm run-command invoke` under the OXPd agent service principal, inside resource group `oxpd2-dev-rg`. Its script was exactly `systemctl restart azbridge.service 2>&1; printf 'RESTART-RC %s\n' "$?"` (70 characters, sha256 prefix `d743326b1806`), and the VM answered `RESTART-RC 0`. Only the service was restarted. The VM was not restarted, and no role, secret, setting, extension or deployment was changed. Cost: A$0.

## Its proof

- **The process.** The main pid changed from 2038 to 3212. The new process started 5795 s after its configuration file was written. The configuration file's sha256 (`77f4c9fe...`) and its clock (epoch 1796021208) were the same before and after.
- **No VM boot.** The configuration clock is unchanged, and the boot rewrites that file on every boot. The unit's journal for the current boot is 19 lines. It still starts at the 06:46 boot and holds exactly two "Stopping" lines: the boot's package stop at 06:46:45.680537 and this restart at 08:23:23.579479.
- **The listener.** The Relay hybrid connection `lab-to-server` (namespace `oxpd2-mock-relay`) read `listenerCount 0` before the restart. It read `listenerCount 1` on the first read after it, about 73 s after the restart command returned. That is the hybrid connection the design names: the server's `RemoteForward` and the lab connector's planned Sender role are both on `lab-to-server`. The count is the entity's total and does not by itself name the listener. Two lines attribute it to azbridge:
  - azbridge's own journal: pid 3212 logs `RemoteForwardBridgeOnline` for `sb://oxpd2-mock-relay.servicebus.windows.net/lab-to-server` at 08:23:25.
  - The VM's socket table: pid 3212 holds one established TCP connection to the Relay's private endpoint, 10.232.0.68:443.
- **Login and secrets.** The agent signed out afterwards. No token or secret value appeared in any printout.
- **The gate.** An independent read-only gate (G1) passed it, with findings: the listener attribution above, the 73 s clock basis, and the limit below.

## Its limit

The restart fixes only the running process. The boot script at the repository's `main` (`ee89ecfd3f93c1fcfafb577021ecc38691582871`) is still in the old order: `packaging/linux/boot.sh` line 250 runs `dpkg -i` (the package starts azbridge), line 252 then writes the configuration, and line 256 runs `systemctl enable --now`, which does not restart a running service. That file has no restart line. Its sha256 (`8d6878eb...`) equals the script the VM boots. **The next boot of the VM will bring back the stale process.** The fix is pull request 96, open and not merged at 20:10 AEDT on 2026-11-30. It must be merged and deployed before any reboot of `oxpd2-mock-vm-server` is planned.

This proof does not cover four things: whether a lab-side sender can reach the listener (no lab connector exists yet, and the public endpoint stays Disabled), whether the listener stays up beyond the one read, the forward into the server on 127.0.0.1:443, or azbridge's log level.
