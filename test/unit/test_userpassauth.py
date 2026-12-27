import pytest

from openshift.helper.userpassauth import OCPLoginConfiguration


@pytest.mark.parametrize('discard_unknown_keys', [False, True])
def test_login_configuration(discard_unknown_keys):
    host = 'https://api.example.test:6443'
    config = OCPLoginConfiguration(host=host, discard_unknown_keys=discard_unknown_keys)

    assert config.host == host
    assert config.discard_unknown_keys is discard_unknown_keys
