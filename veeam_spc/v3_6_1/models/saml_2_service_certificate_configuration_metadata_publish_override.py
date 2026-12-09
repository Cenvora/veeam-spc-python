from enum import StrEnum


class Saml2ServiceCertificateConfigurationMetadataPublishOverride(StrEnum):
    DONOTPUBLISH = "DoNotPublish"
    NONE = "None"
    PUBLISHENCRYPTION = "PublishEncryption"
    PUBLISHSIGNING = "PublishSigning"
    PUBLISHUNSPECIFIED = "PublishUnspecified"

    def __str__(self) -> str:
        return str(self.value)
