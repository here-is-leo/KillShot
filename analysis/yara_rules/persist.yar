rule PyThreatLab_Persistence
{
    meta:
        author = "PyThreatLab Research"
        mitre_attack = "T1547.001, T1546.018"
        severity = "medium"
    strings:
        $s1 = "CurrentVersion\\Run" ascii
        $s2 = "site-packages" ascii
        $s3 = ".pth" ascii
        $s4 = "schtasks" ascii
    condition:
        2 of ($s*) and filesize < 30KB
}