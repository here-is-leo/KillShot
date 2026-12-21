rule PyThreatLab_ReversibleRansom
{
    meta:
        author = "PyThreatLab Research"
        mitre_attack = "T1486"
        severity = "high"
        note = "این نمونه قابل بازگشت است — کلید در sandbox ذخیره می‌شود"
    strings:
        $s1 = "Fernet.generate_key" ascii
        $s2 = ".enc" ascii
        $s3 = "key.bin" ascii
        $s4 = "encrypt_targets" ascii
    condition:
        3 of ($s*) and filesize < 30KB
}