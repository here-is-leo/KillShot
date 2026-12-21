rule PyThreatLab_Beacon
{
    meta:
        author = "PyThreatLab Research"
        mitre_attack = "T1071, T1571"
        severity = "medium"
    strings:
        $s1 = "socket.socket" ascii
        $s2 = "127.0.0.1" ascii
        $s3 = "beacon" ascii
        $s4 = "4444" ascii
    condition:
        3 of ($s*) and filesize < 30KB
}