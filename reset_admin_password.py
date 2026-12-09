"""Confere ou redefine uma senha administrativa no Neon usando .env.local."""

import argparse
import json
import secrets
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from dotenv import dotenv_values, set_key

from app.models import Usuario


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--email', required=True, help='E-mail da conta existente')
    parser.add_argument('--reset', action='store_true', help='Gerar e aplicar uma nova senha')
    args = parser.parse_args()
    target = args.email.strip().lower()
    env_file = Path(__file__).resolve().with_name('.env.local')
    config = dotenv_values(env_file)
    connection = config.get('DATABASE_URL') or ''
    parsed = urlparse(connection)
    if parsed.scheme not in ('postgres', 'postgresql') or not parsed.hostname or not parsed.hostname.endswith('.neon.tech'):
        raise SystemExit('Configure uma DATABASE_URL PostgreSQL do Neon no .env.local.')

    def query(sql, params):
        request = Request(
            'https://' + parsed.hostname + '/sql',
            data=json.dumps({'query': sql, 'params': params}).encode(),
            headers={'Content-Type': 'application/json',
                     'Neon-Connection-String': connection,
                     'Neon-Raw-Text-Output': 'true', 'Neon-Array-Mode': 'true'},
            method='POST',
        )
        try:
            with urlopen(request, timeout=25) as response:
                result = json.load(response)
        except HTTPError as exc:
            raise SystemExit(f'Falha HTTP {exc.code}. Confira a conexao e o acesso ao Neon.') from None
        except (URLError, TimeoutError):
            raise SystemExit('Nao foi possivel conectar ao Neon. Confira a rede e o proxy.') from None
        names = [field['name'] for field in result['fields']]
        return [dict(zip(names, row)) for row in result['rows']]

    users = query(
        'SELECT id, username, email, is_active, password_hash FROM usuario WHERE lower(email) = $1',
        [target],
    )
    if len(users) != 1:
        raise SystemExit(f'Encontradas {len(users)} contas. Nenhuma senha alterada.')
    user = users[0]
    print(f"Conta: {user['username']} ({user['email']})", flush=True)
    if user['is_active'] not in ('t', True):
        raise SystemExit('A conta esta desativada. Nenhuma senha alterada.')
    if not args.reset:
        print('Consulta concluida. Use --reset para redefinir a senha.')
        return

    password = 'aA9!' + secrets.token_urlsafe(24)
    model = Usuario()
    model.set_password(password)
    if not model.check_password(password):
        raise SystemExit('Falha ao validar a senha gerada. Banco preservado.')

    # Salvar antes da atualizacao permite recuperar a senha se a resposta se perder.
    set_key(str(env_file), 'ADMIN_PASSWORD', password)
    if dotenv_values(env_file).get('ADMIN_PASSWORD') != password:
        raise SystemExit('Falha ao salvar a senha no .env.local. Banco preservado.')
    updated = query(
        'UPDATE usuario SET password_hash = $1 '
        'WHERE id = $2 AND lower(email) = $3 AND password_hash = $4 AND is_active = TRUE '
        'RETURNING id',
        [model.password_hash, user['id'], target, user['password_hash']],
    )
    if len(updated) != 1:
        raise SystemExit('A conta mudou desde a consulta. Nenhuma senha alterada por este comando.')
    saved = query('SELECT password_hash FROM usuario WHERE id = $1 AND lower(email) = $2',
                  [user['id'], target])
    if len(saved) != 1 or not Usuario(password_hash=saved[0]['password_hash']).check_password(password):
        raise SystemExit('Atualizacao enviada, mas a verificacao falhou. Confira a conta antes de tentar novamente.')
    print('Senha redefinida e verificada no banco. Nova senha: ADMIN_PASSWORD no .env.local.')
    print(f"Login em /admin/login com o usuario: {user['username']}")


if __name__ == '__main__':
    main()
