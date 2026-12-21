rule PyThreatLab_ReverseShell
{
    meta:
        author = "PyThreatLab Research"
        mitre_attack = "T1059.006"
        severity = "high"
    strings:
        $s1 = "subprocess.check_output" ascii
        $s2 = "shell=True" ascii
        $s3 = "shell>" ascii
        $s4 = "whitelist" ascii
    condition:
        2 of ($s*) and filesize < 30KB
}