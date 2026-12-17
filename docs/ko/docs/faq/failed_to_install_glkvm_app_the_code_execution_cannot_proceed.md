# Windows에서 GLKVM 앱 설치 실패: "The code execution cannot proceed" {#failed-to-install-glkvm-app-on-windows-the-code-execution-cannot-proceed}

Windows에서 GLKVM 앱을 설치할 때 "The code execution cannot proceed because VCRUNTIME140_1.dll was not found"(VCRUNTIME140_1.dll을 찾을 수 없어 코드를 실행할 수 없음)라는 오류가 발생할 수 있습니다.

![system error](https://static.gl-inet.com/docs/kvm/faq/failed_to_install_glkvm_app/system_error.png){class="glboxshadow"}

이 오류는 Visual C++ 런타임 종속성이 누락되어 발생합니다. 앱에는 Visual C++ 재배포 가능 패키지에서 제공하는 특정 DLL 파일이 필요합니다.

다음 단계를 따르세요.

1. 공식 Microsoft 웹사이트 [여기](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170){target="_blank"}에서 Visual Studio용 최신 Visual C++ 재배포 가능 패키지를 다운로드하세요.

2. 패키지를 설치하고 컴퓨터를 다시 시작하십시오.

    일부 보안 도구는 설치 파일을 잘못 차단할 수 있으므로 바이러스 백신 소프트웨어를 일시적으로 비활성화하십시오.

    ??? "Visual C++ 종속성이 올바르게 설치되었는지 어떻게 확인합니까?"

        1. Windows에서 Control Panel > Programs > Programs and Features로 이동하세요.

        2. "Microsoft Visual C++ 2015-2022 Redistributable"(x64/x86)과 같은 항목을 찾으세요. 누락된 경우 위 링크를 통해 설치하세요.

3. GLKVM 앱 설치 프로그램을 다시 실행하세요.

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
