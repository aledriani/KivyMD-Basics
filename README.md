# Calculadora de Área do Triângulo (Flet 0.28)

Aplicativo mobile em Python (Flet 0.28) para calcular a área de um triângulo: área = (base × altura) ÷ 2.

## Executar localmente

1. Crie e ative um ambiente virtual (opcional, mas recomendado).
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute o app:

```bash
python main.py
```

O app pode abrir no navegador ou em uma janela nativa, dependendo do ambiente.

## Testar no Android durante o desenvolvimento

Com o app Flet no dispositivo e o PC/celular na mesma rede:

```bash
flet run --android
```

Um QR code será exibido no terminal; escaneie com o app Flet no Android para abrir o app no dispositivo.

## Build para Android (APK)

Pré-requisitos comuns:
- Docker instalado (recomendado para builds reprodutíveis), ou
- JDK + Android SDK/NDK para build local

Gerar APK:

```bash
flet build apk --verbose
```

O APK de debug é gerado em uma pasta `build/android` (o nome final pode variar por versão/ambiente, por exemplo `app-debug.apk`). Para release assinado, configure keystore e variáveis conforme a documentação do Flet/Android.

Instalação via ADB (exemplo):

```bash
adb install -r build/android/app-debug.apk
```

Referências:
- Documentação do Flet: https://flet.dev
- Guias de build mobile do Flet: https://flet.dev/docs/guides