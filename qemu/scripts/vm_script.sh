export MAMBA_ROOT_PREFIX=$HOME/micromamba
$HOME/bin/micromamba clean --all -y >/dev/null 2>&1 || true
grep -q 'sage/bin' $HOME/.bashrc || echo 'export PATH="$HOME/sage/bin:$PATH"' >> $HOME/.bashrc
rm -f $HOME/sage_install*.log $HOME/.bash_history
rm -rf $HOME/.cache/pip $HOME/.cache/matplotlib 2>/dev/null
sudo apt-get clean
sudo journalctl --vacuum-size=50M >/dev/null 2>&1 || true
df -h / | tail -1; du -sh $HOME/sage 2>/dev/null | tail -1
sync; sudo poweroff