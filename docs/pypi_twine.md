# Configuring Twine for Uploading to PyPI

Twine is the standard command-line tool for uploading Python distributions (sdists and wheels) to PyPI and compatible indexes.

## 1. Prerequisites

- A PyPI account (and a TestPyPI account at [test.pypi.org](https://test.pypi.org))
- Two-factor authentication enabled on PyPI
- A project with metadata in `pyproject.toml`, a README and a LICENSE

## 2. Install Twine and Build

```bash
pip install --upgrade build twine
# or, isolated:
pipx install twine
uv tool install twine
```

Verify:

```bash
twine --version
python -m build --version
```

## 3. Create an API Token

1. Log in to PyPI and open **Account settings → API tokens**.
2. Click **Add API token**.
3. Scope it to a single project where possible. The first upload of a new project needs an account-wide token.
4. Copy the token (it starts with `pypi-`). It is shown only once.

Repeat on [test.pypi.org](https://test.pypi.org) for a TestPyPI token. The tokens are separate.

## 4. Provide Credentials

Twine authenticates with the username `__token__` and the token as the password.

### Option A: `~/.pypirc`

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
username = __token__
password = pypi-AgEIcHlwaS5vcmc...

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-AgENdGVzdC5weXBp...
```

Restrict the file's permissions:

```bash
chmod 600 ~/.pypirc
```

On Windows, the file is `%USERPROFILE%\.pypirc`.

### Option B: Environment variables

```bash
export TWINE_USERNAME=__token__
export TWINE_PASSWORD=pypi-AgEIcHlwaS5vcmc...
```

PowerShell:

```powershell
$env:TWINE_USERNAME = "__token__"
$env:TWINE_PASSWORD = "pypi-AgEIcHlwaS5vcmc..."
```

Other supported variables are `TWINE_REPOSITORY`, `TWINE_REPOSITORY_URL` and `TWINE_NON_INTERACTIVE`.

### Option C: Keyring (optional)

```bash
pip install keyring
```

Twine can then store and read credentials from your OS keychain. It prompts for them on the first run.

### Option D: Interactive prompt

If nothing is configured, Twine asks for the username (`__token__`) and the password (your token).

## 5. Build and Check

```bash
rm -rf dist/
python -m build
twine check dist/*
```

`twine check` validates the metadata and confirms the long description will render on PyPI.

## 6. Upload to TestPyPI First

```bash
twine upload --repository testpypi dist/*
```

Test the install:

```bash
pip install --index-url https://test.pypi.org/simple/ \
    --extra-index-url https://pypi.org/simple/ your-package
```

## 7. Upload to PyPI

```bash
twine upload dist/*
# CI / headless:
twine upload --non-interactive dist/*
```

## 8. CI/CD (GitHub Actions)

With a stored secret:

```yaml
- name: Publish
  env:
    TWINE_USERNAME: __token__
    TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
  run: twine upload dist/*
```

Better: use **Trusted Publishing (OIDC)**, which needs no stored secret.

1. On PyPI, open the project's **Settings → Publishing**.
2. Add a trusted publisher with your GitHub owner, repository, workflow filename and (optionally) environment name.
3. Use `pypa/gh-action-pypi-publish` in the workflow with `permissions: id-token: write`.

## 9. Troubleshooting

| Problem                                      | Fix                                                                                                   |
|:---------------------------------------------|:------------------------------------------------------------------------------------------------------|
| `403 Invalid or non-existent authentication` | Username must be exactly `__token__`. Check that the token is for the right index (PyPI vs TestPyPI). |
| `400 File already exists`                    | Versions are immutable. Bump the version and rebuild.                                                 |
| `twine check` fails on the README            | Make sure `readme = "README.md"` is set and the Markdown is valid.                                    |
| Token scope error                            | Use a project-scoped token, or an account-wide token for the first upload.                            |

## 10. Security Tips

- Never commit tokens or `.pypirc` to version control.
- Use project-scoped tokens and rotate them periodically.
- Prefer Trusted Publishing in CI.
- Always test on TestPyPI first.
