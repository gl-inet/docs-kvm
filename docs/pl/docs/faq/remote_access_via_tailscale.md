# Jak uzyskać zdalny dostęp do KVM przez Tailscale {#how-to-access-kvm-remotely-via-tailscale}

GL.iNet KVM ma zintegrowaną obsługę Tailscale, dzięki czemu możesz powiązać go z wirtualną siecią Tailscale w celu uzyskania dostępu zdalnego, bez instalacji aplikacji GLKVM ani korzystania z usługi chmurowej. Jest to szczególnie przydatne, gdy urządzenie sterujące nie działa pod kontrolą Windows, macOS, Androida ani iOS (więc nie można na nim zainstalować aplikacji GLKVM) lub gdy nie chcesz korzystać z aplikacji GLKVM ani usługi chmurowej.

Wykonaj poniższe czynności, aby uzyskać zdalny dostęp do GL.iNet KVM przez Tailscale.

## Powiązanie KVM z Tailscale {#bind-kvm-to-tailscale}

**Przed rozpoczęciem podłącz KVM i urządzenie sterujące do tej samej sieci lokalnej.**

1. Otwórz przeglądarkę na urządzeniu sterującym. Zalecamy Chrome lub Edge ze względu na lepszą zgodność.

2. Zaloguj się lokalnie do konsoli KVM za pomocą nazwy domeny lub adresu IP. W tym przykładzie użyjemy domyślnej domeny.

    Wpisz `glkvm.local` w pasku adresu. Nastąpi przekierowanie do strony logowania GLKVM. Wpisz hasło administratora.

    ![Dostęp lokalny za pomocą nazwy domeny](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. Po zalogowaniu przejdź do **Apps Center** -> **Tailscale**. Włącz Tailscale i kliknij **Bind Device**.

    ![Włączanie Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. Nastąpi przekierowanie do strony logowania Tailscale. Wpisz adres e-mail, aby się zalogować.

    ![Logowanie do Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. Po zalogowaniu strona poinformuje o zamiarze połączenia urządzenia glkvm z Twoją siecią tailnet. Kliknij **Connect**.

    ![Łączenie KVM z siecią tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    Urządzenie KVM zostanie powiązane z siecią tailnet.

    ![KVM został powiązany](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Nastąpi przekierowanie do konsoli Tailscale, gdzie w sekcji **Machines** będzie widoczne urządzenie o nazwie **glkvm**.

    ![Konsola Tailscale z urządzeniem KVM](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Powiązanie urządzenia sterującego {#bind-the-controlling-device}

Poniższy przykład pokazuje, jak powiązać laptop z Windows, pełniący rolę urządzenia sterującego, z siecią Tailscale.

1. Zainstaluj na laptopie Tailscale, pobierając go [tutaj](https://tailscale.com/download){target="_blank"}.

2. Uruchom Tailscale na laptopie i zaloguj się za pomocą tego samego adresu e-mail.

    ![Logowanie do Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. Po zalogowaniu strona poinformuje o zamiarze połączenia laptopa (urządzenia sterującego) z Twoją siecią tailnet. Kliknij **Connect**.

    ![Łączenie komputera z siecią tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Laptop zostanie powiązany z siecią tailnet.

    ![Komputer został powiązany](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Nastąpi przekierowanie do konsoli Tailscale, gdzie urządzenie sterujące także będzie widoczne w sekcji **Machines**.

    ![Konsola Tailscale z oboma urządzeniami](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Dostęp zdalny przez Tailscale {#remote-access-via-tailscale}

W konsoli Tailscale kliknij **Address** urządzenia glkvm (w tym przykładzie `100.104.185.26`).

![Odczytywanie wirtualnego adresu IP](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

Zobaczysz cztery wartości:

- glkvm (nazwa urządzenia)
- glkvm.tail1fd0.ts.net (domena przydzielona przez Tailscale)
- fd7a:115c:a1e0:301:b92f (wirtualny adres IPv6)
- 100.104.185.26 (wirtualny adres IPv4).

Są one przydzielane przez Tailscale do identyfikacji urządzenia i komunikacji w sieci wirtualnej. Możesz uzyskać zdalny dostęp do KVM za pomocą domeny przydzielonej przez Tailscale, wirtualnego adresu IPv4 lub wirtualnego adresu IPv6.

Jako przykład posłuży wirtualny adres IPv4.

1. Skopiuj wirtualny adres IPv4 urządzenia KVM.

2. Otwórz nową kartę i wklej adres IP w pasku adresu.

    ![Dostęp za pomocą wirtualnego adresu IP](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Może pojawić się ostrzeżenie o prywatności. [Dlaczego pojawia się to ostrzeżenie?](privacy_error_from_your_browser.md){target="_blank"}

    ![Ostrzeżenie o prywatności](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Kliknij **Advanced**, a następnie **Proceed to 100.104.185.26**. Nastąpi przekierowanie do strony logowania GLKVM.

    ![Kontynuowanie mimo ostrzeżenia](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Wpisz hasło administratora, aby się zalogować. Możesz teraz uzyskać dostęp do GL.iNet KVM i urządzenia docelowego przez wirtualny adres IP Tailscale.

    ![Dostęp zdalny został nawiązany](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## Konfiguracja KVM jako węzła wyjściowego {#set-up-kvm-as-an-exit-node}

Podczas uzyskiwania dostępu zdalnego do urządzenia KVM przez Tailscale możesz również skonfigurować je jako **Exit Node** (węzeł wyjściowy), aby kierować ruch internetowy urządzenia sterującego przez sieć urządzenia KVM. Ta konfiguracja nie jest wymagana, jeśli potrzebujesz jedynie dostępu zdalnego do konsoli KVM przez Tailscale.

Wykonaj poniższe czynności, aby skonfigurować **glkvm** jako węzeł wyjściowy Tailscale. W tym przykładzie urządzeniem sterującym jest laptop.

Przed rozpoczęciem upewnij się, że urządzenie KVM i laptop są połączone z tą samą siecią Tailscale, a urządzenie KVM ma połączenie z Internetem.

1. Zaloguj się do konsoli KVM i przejdź do **Apps Center** -> **Tailscale**. Zaznacz pole wyboru **Run** obok **Exit Node**.

    ![Włączanie węzła wyjściowego](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Otwórz [konsolę administracyjną Tailscale](https://login.tailscale.com/admin/machines) i znajdź urządzenie KVM na liście urządzeń. Pod jego nazwą powinna pojawić się etykieta **Exit Node**.

    ![Węzeł wyjściowy na liście urządzeń](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Kliknij ikonę z trzema kropkami po prawej stronie i wybierz **Edit exit node**.

    ![Edycja węzła wyjściowego](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Zaznacz **Allow exit node routing for glkvm**, a następnie kliknij **Save**.

    ![Zezwalanie na routing przez węzeł wyjściowy](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Po zastosowaniu zmian etykieta **Exit Node** pod nazwą urządzenia **glkvm** zmieni kolor na niebieski.

    ![Zatwierdzony węzeł wyjściowy](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Wybierz glkvm jako węzeł wyjściowy dla laptopa.

    Uruchom Tailscale na laptopie. Ikona Tailscale pojawi się w zasobniku systemowym w prawym dolnym rogu ekranu.

    Kliknij tę ikonę prawym przyciskiem myszy, kliknij **Exit nodes** i wybierz glkvm.

    ![Wybór węzła wyjściowego](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Od tej chwili cały ruch internetowy z laptopa będzie przechodzić przez glkvm.

4. Sprawdź łączność.

    1. Na laptopie otwórz przeglądarkę i przejdź do strony [ipcheck.ing](https://ipcheck.ing/) lub innej witryny do sprawdzania adresu IP. Strona wyświetli publiczny adres IP węzła wyjściowego Tailscale, co potwierdzi, że laptop uzyskuje dostęp do Internetu przez ten węzeł (w tym przykładzie glkvm znajduje się w Hongkongu).

        ![Sprawdzanie adresu IP węzła wyjściowego](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Naciśnij `Win+R`, wpisz `cmd` i naciśnij Enter, aby otworzyć wiersz polecenia. Następnie uruchom polecenie `tracert google.com`, aby prześledzić trasę do Google. W tym przykładzie pierwszym przeskokiem jest glkvm, co wskazuje, że ruch testowy przechodzi przez węzeł wyjściowy KVM.

        ![Sprawdzanie trasy połączenia](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Odłącz węzeł wyjściowy, aby przeprowadzić test porównawczy.

        Kliknij prawym przyciskiem myszy ikonę Tailscale w zasobniku systemowym w prawym dolnym rogu ekranu, kliknij **Exit nodes** i wybierz **None**, aby przestać korzystać z węzła wyjściowego.

        ![Odłączanie węzła wyjściowego](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Otwórz nową kartę przeglądarki i przejdź do strony [ipcheck.ing](https://ipcheck.ing/) lub innej usługi do sprawdzania adresu IP. Strona wyświetli teraz publiczny adres IP Twojego lokalnego połączenia, co potwierdzi, że laptop uzyskuje dostęp do Internetu przez to połączenie zamiast przez węzeł wyjściowy (w tym przykładzie w Bogocie).

        ![Sprawdzanie lokalnego publicznego adresu IP](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Więcej informacji znajdziesz w dokumentacji [Węzły wyjściowe (kierowanie całego ruchu)](https://tailscale.com/docs/features/exit-nodes).

??? note "Co zrobić, jeśli po wybraniu KVM jako węzła wyjściowego nie mam dostępu do Internetu?"

    Jeśli po wybraniu urządzenia KVM jako węzła wyjściowego strony internetowe się nie wczytują, przyczyną może być problem z rozwiązywaniem nazw DNS.

    Otwórz aplikację Tailscale na laptopie, przejdź do **Settings** i wyłącz **Tailscale DNS**.

    ![Ustawienia Tailscale DNS](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Spróbuj ponownie otworzyć stronę internetową. Wyłączenie **Tailscale DNS** nie wyłącza węzła wyjściowego.

## Konfiguracja tras podsieci {#set-up-subnet-routes}

Podczas uzyskiwania dostępu zdalnego do urządzenia KVM przez Tailscale możesz również włączyć **Subnet Routes** (trasy podsieci), aby uzyskać dostęp do innych urządzeń w sieci lokalnej urządzenia KVM, nawet jeśli nie mają zainstalowanego Tailscale. Ta konfiguracja nie jest wymagana, jeśli potrzebujesz jedynie dostępu zdalnego do konsoli KVM przez Tailscale.

W tym przykładzie urządzenie KVM jest podłączone do routera Flint 3 (GL-BE9300) w podsieci `192.168.8.0/24`, a urządzeniem sterującym jest laptop.

Przed rozpoczęciem upewnij się, że urządzenie KVM i laptop są połączone z tą samą siecią Tailscale.

1. Zaloguj się do konsoli KVM i przejdź do **Apps Center** -> **Tailscale**. Zaznacz pole wyboru **Run** obok **Subnet Routes**.

    ![Włączanie tras podsieci](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Sprawdź, czy wyświetlana podsieć odpowiada sieci lokalnej, do której chcesz uzyskać dostęp (w tym przykładzie `192.168.8.0/24`).

2. Otwórz [konsolę administracyjną Tailscale](https://login.tailscale.com/admin/machines) i znajdź urządzenie KVM na liście urządzeń.

    ![Urządzenie KVM na liście urządzeń](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Kliknij ikonę z trzema kropkami po prawej stronie i wybierz **Edit subnet routes**.

    ![Edycja tras podsieci](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Zaznacz podsieć, do której chcesz uzyskać dostęp, a następnie kliknij **Save**, aby ją zatwierdzić.

    ![Zatwierdzanie trasy podsieci](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Po zastosowaniu zmian etykieta **Subnets** pod nazwą urządzenia **glkvm** zmieni kolor na niebieski.

    ![Zatwierdzona trasa podsieci](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. Na laptopie otwórz przeglądarkę i przejdź pod adres `http://192.168.8.1`. Jeśli wczyta się internetowy panel administracyjny routera Flint 3, oznacza to, że dostęp do routera przez trasę podsieci urządzenia KVM został nawiązany.

    Aby uzyskać dostęp do innych urządzeń w rozgłaszanej podsieci, użyj ich lokalnych adresów IP i odpowiednich portów usług. Urządzenia docelowe muszą zezwalać na dostęp do tych usług.

    ![Dostęp do routera przez trasę podsieci](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Masz jeszcze pytania? Odwiedź nasze [forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
