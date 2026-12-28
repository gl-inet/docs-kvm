# Comet Q (GL-RMQ1) — przewodnik po konsoli {#comet-q-gl-rmq1-console-guide}

**Uwaga:** Jeśli napotkasz problemy podczas korzystania z Comet Q, zajrzyj do [często zadawanych pytań o Comet Q](faqs.md), aby poznać ograniczenia funkcji i sposoby rozwiązywania problemów.

---

## Sesja {#session}

W konsoli przejdź do **Session**. Strona ustawień obejmuje cztery sekcje:

- [Wideo](#video)
- [Dźwięk](#audio)
- [Klawiatura](#keyboard)
- [Mysz](#mouse)

### Wideo {#video}

W konsoli możesz dostosować ustawienia wideo, takie jak EDID, jakość i przesyłanie obrazu oraz orientacja ekranu.

![video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-video.png){class="glboxshadow"}

- **Type**: wybierz typ sterowanego urządzenia.

    System automatycznie stosuje zalecany tryb myszy i ustawienia EDID, aby zapewnić optymalne proporcje obrazu i dokładność sterowania. Zmień tę opcję, jeśli urządzenie nie zostało prawidłowo rozpoznane lub chcesz użyć niestandardowego typu.

- **EDID**: skrót od Extended Display Identification Data; umożliwia automatyczne dopasowanie optymalnych parametrów wyświetlania.

    Ustawienie domyślne sprawdza się w większości sytuacji i zwykle nie wymaga zmiany. Szczegóły znajdziesz [tutaj](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}. Jeśli po zmianie EDID obraz się nie odświeża, uruchom ponownie sterowane urządzenie.

- **Transfer**: wybierz metodę przesyłania obrazu: WebRTC lub Direct. WebRTC zapewnia płynny obraz i stabilny dźwięk. Direct oferuje niskie opóźnienia i bezstratny obraz, ale nie obsługuje przesyłania dźwięku.

- **Quality**: dostosuj jakość obrazu do warunków sieciowych i wymaganej rozdzielczości, wybierając Low/Medium/High/Ultra-high/Lossless.

- **Orientation**: ustaw kąt obrotu obrazu konsoli na 0°/90°/180°/270°.

- **View**: określa sposób skalowania obrazu przy zmianie rozmiaru okna przeglądarki. Dostępne opcje: Adaptive, Best Picture Quality, Original Pixel.

### Dźwięk {#audio}

Możesz dostosować ustawienia dźwięku urządzenia sterowanego.

![audio](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-audio.png){class="glboxshadow"}

- **Speaker**: steruje dźwiękiem wychodzącym z sterowanego urządzenia (np. dźwiękami systemowymi lub dźwiękiem filmów).

- **Microphone**: przesyła lokalny dźwięk (np. Twój głos) z urządzenia sterującego do urządzenia zdalnego. Obsługuje wyciszanie jednym kliknięciem i skrót aktywujący mikrofon podczas przytrzymywania (Press To Speak).

    **Uwaga**: Przed użyciem skrótu należy go ręcznie skonfigurować w [ustawieniach](#usb-devices).

### Klawiatura {#keyboard}

Sekcja Keyboard umożliwia skonfigurowanie obsługi klawiatury na sterowanym urządzeniu.

![keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: natychmiast zwalnia klawisze. Każde naciśnięcie jest przesyłane jako pojedyncze szybkie naciśnięcie i zwolnienie, co zapobiega zablokowaniu klawiszy lub niezamierzonemu powtarzaniu znaków podczas zdalnego sterowania.

- **Show Virtual Keyboard**: wyświetla klawiaturę ekranową w konsoli i umożliwia jej używanie.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-show-virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: zamienia klawisze Cmd i Ctrl, aby zapewnić zgodność klawiatury między różnymi systemami operacyjnymi.

### Mysz {#mouse}

Możesz dostosować ustawienia myszy, aby wygodniej korzystać ze sterowanego urządzenia.

![mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-mouse.png){class="glboxshadow"}

- **Show Local Cursor**: wyświetla na ekranie kursor myszy bieżącego urządzenia.

- **Mouse Jiggle**: symuluje niewielkie, okresowe ruchy myszy, aby zapobiec uśpieniu sterowanego urządzenia wskutek długiej bezczynności, np. podczas zdalnych spotkań lub zarządzania serwerami.

- **Scroll Rate**: określa szybkość przewijania kółkiem myszy lub liczbę wierszy/jednostek przewijanych przy obrocie kółka, wpływając na szybkość przesuwania treści na zdalnym ekranie.

- **Scroll Direction**: określa, czy obrót kółka myszy w górę lub w dół przesuwa treść na zdalnym ekranie w tym samym kierunku (przewijanie naturalne), czy w przeciwnym (przewijanie tradycyjne).

    Dostępne są cztery tryby kierunku: Standard, Vertical Invert, Horizontal Invert i Both Invert.

- **Mouse Mode**: umożliwia przełączanie między trybami Absolute Mode i Relative Mode, aby zapewnić płynne i dokładne sterowanie kursorem w różnych zastosowaniach zdalnych.

    !!! note "Czym różnią się Absolute Mode i Relative Mode?"

        - **Relative Mode**: pozycja myszy jest obliczana na podstawie ruchu zamiast stałych współrzędnych ekranu. Aby sterować myszą, kliknij wewnątrz okna zdalnego. Kursor jest zablokowany w obszarze zdalnego ekranu i nie można go płynnie wyprowadzić poza ten obszar. Ten tryb zapewnia lepszą zgodność z BIOS-em, starszymi systemami i urządzeniami wbudowanymi.

        - **Absolute Mode**: pozycja myszy odpowiada dokładnym współrzędnym ekranu. Zdalny kursor płynnie i precyzyjnie podąża za lokalnym, umożliwiając swobodne przechodzenie między ekranem lokalnym a zdalnym. Tryb sprawdza się podczas codziennej pracy z pulpitem i precyzyjnych operacji, choć transmisja sieciowa może powodować niewielkie opóźnienie.

        Do płynnej codziennej pracy używaj trybu Absolute. Tryb Relative sprawdza się w BIOS-ie, na starszych urządzeniach bez obsługi pozycjonowania bezwzględnego lub gdy chcesz uniknąć przypadkowego ruchu kursora.

- **Relative Sensitivity**: opcja dostępna, gdy ustawienie Mouse Mode ma wartość Relative.

- **Primary Button**: wybierz lewy lub prawy przycisk jako główny przycisk myszy. Ta funkcja została wprowadzona dla Comet Q w firmware v1.10.1.

## Narzędzia {#toolbox}

W konsoli przejdź do **Toolbox**. Strona narzędzi obejmuje pięć sekcji:

- [Schowek](#clipboard)
- [OCR](#ocr)
- [Skróty](#shortcut)
- [Wake on LAN](#wake-on-lan)
- [Terminal](#terminal)

### Schowek {#clipboard}

Schowek pozwala łatwo wklejać tekst z urządzenia sterującego do sterowanego bez przesyłania plików.

![Schowek w narzędziach](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR (optyczne rozpoznawanie znaków) pozwala wybrać obszar zdalnego ekranu i łatwo wyodrębnić z niego tekst. Ta funkcja została wprowadzona dla Comet Q w firmware v1.10.1.

Aby z niej skorzystać, kliknij strzałkę w dół i wybierz język rozpoznawania: chiński, angielski lub tryb dwujęzyczny (Zh/En).

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-ocr.png){class="glboxshadow"}

Następnie kliknij **Capture**. Zdalny ekran zostanie przyciemniony. Zaznacz prostokątem tekst, który chcesz wyodrębnić, a system automatycznie go rozpozna. Rozpoznany tekst możesz skopiować.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/ocr-copy-text.png){class="glboxshadow"}

Dzięki tej funkcji możesz łatwo przechwycić tekst ze zdalnego ekranu (sterowanego urządzenia) i skopiować go na lokalne urządzenie sterujące.

### Skróty {#shortcut}

Skróty pozwalają szybciej wykonywać działania bez użycia klawiatury ekranowej, usprawniając codzienną pracę. Tutaj znajdziesz często używane skróty.

![Skróty w narzędziach — krok 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

Kliknij **Modify**, aby dostosować dostępne skróty.

![Skróty w narzędziach — krok 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}

### Wake-on-LAN {#wake-on-lan}

Wake-on-LAN (WOL) to technologia umożliwiająca zdalne włączenie sterowanego urządzenia lub wybudzenie go ze stanu niskiego poboru energii.

Kliknij **Add Device** i wybierz urządzenie z tej samej sieci LAN.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-wake-on-lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-device.png){class="glboxshadow" width=500}

Jeśli urządzenia, które chcesz dodać, nie ma na liście, kliknij **Add Manually** i wpisz jego nazwę oraz adres MAC.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-manually.png){class="glboxshadow" width=500}

### Terminal {#terminal}

Możesz otworzyć terminal urządzenia Comet Q, aby wprowadzić zaawansowane ustawienia. Kliknij **Access**.

![Terminal w narzędziach — krok 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

Nastąpi przekierowanie do terminala GLKVM.

![Terminal w narzędziach — krok 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## Nośniki wirtualne {#virtual-media}

W konsoli przejdź do **Virtual Media**. Comet Q może emulować dysk USB z możliwością odczytu i zapisu, umożliwiając udostępnianie plików między urządzeniem sterującym a sterowanym oraz zarządzanie nimi.

![Nośniki wirtualne](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### Udostępnianie plików {#file-sharing}

**Aby udostępnić pliki z urządzenia sterującego sterowanemu urządzeniu, wykonaj poniższe kroki.**

1. Przeciągnij pliki z urządzenia sterującego do pola przesyłania lub kliknij to pole, aby je wybrać. Możesz też przesłać pliki z adresu URL.

    Po przesłaniu pliki będą widoczne w następujący sposób.

    ![Udostępnianie plików — krok 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. Kliknij **Mount To Remote** -> **File Sharing**.

    ![Udostępnianie plików — krok 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. W konsoli pojawi się okno z instrukcjami udostępniania plików, jak pokazano poniżej.

    ![Udostępnianie plików — krok 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. Poczekaj chwilę, aż na ekranie pojawi się automatycznie dysk **"GLKVM"**. Pliki przesłane wcześniej z urządzenia sterującego do Comet Q będą udostępnione sterowanemu urządzeniu. Możesz je teraz przeglądać, przenosić i usuwać z tego dysku na sterowanym urządzeniu.

    ![Udostępnianie plików — krok 4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **Wskazówka**: Jeśli dysk nie pojawi się automatycznie, otwórz **This PC** na sterowanym urządzeniu.

    ![Widok This PC](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}

    Następnie znajdź dysk **GLKVM**. Możesz przeglądać, przenosić i usuwać znajdujące się na nim pliki.

5. Aby zakończyć udostępnianie, kliknij **Virtual Media** na pasku narzędzi, a następnie **Stop Sharing**.

    ![Zatrzymywanie udostępniania — krok 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**Aby udostępnić pliki z sterowanego urządzenia urządzeniu sterującemu, wykonaj poniższe kroki.**

1. Na sterowanym urządzeniu przenieś lub skopiuj pliki, które chcesz udostępnić, na dysk **GLKVM**.

    Na przykład plik PDF o nazwie "gl-rm10_datasheet" został przeniesiony z pulpitu sterowanego urządzenia na dysk **GLKVM**.

    ![Udostępnianie plików — krok 5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}

2. Wróć do konsoli Comet Q, kliknij **Virtual Media** na pasku narzędzi, a następnie **Stop Sharing**.

    ![Zatrzymywanie udostępniania — krok 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}

3. Plik pojawi się w sekcji **Virtual Media**, jak pokazano poniżej. Teraz możesz pobrać go z Comet Q na urządzenie sterujące.

    ![Udostępnianie plików — krok 6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### Formatowanie dysku {#format-disk}

Jednym kliknięciem możesz sformatować dysk lub wyłączyć nośniki wirtualne.

![Formatowanie dysku](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format**: usuwa wszystkie dane z dysku i ponownie tworzy strukturę jego systemu plików.

- **Disable**: wyłączenie nośników wirtualnych spowoduje natychmiastowe ponowne uruchomienie urządzenia KVM.

## Centrum aplikacji {#apps-center}

W konsoli przejdź do **Apps Center**. Tutaj znajdziesz zintegrowane aplikacje.

![Centrum aplikacji](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"} to usługa sieci mesh VPN oparta na WireGuard, która tworzy szyfrowane, prywatne połączenia między urządzeniami bez przekierowywania portów ani skomplikowanej konfiguracji zapory.

Comet Q integruje się z Tailscale, umożliwiając zdalny dostęp przez wirtualną sieć Tailscale.

Powiąż Comet Q i urządzenie sterujące z tym samym kontem Tailscale. Następnie wpisz **wirtualny adres IP Tailscale** urządzenia Comet Q w przeglądarce na urządzeniu sterującym, aby uzyskać do niego zdalny dostęp bez instalowania aplikacji GLKVM. Szczegóły znajdziesz [tutaj](../../faq/remote_access_via_tailscale.md){target="_blank"}.

Po powiązaniu konsola wyświetla powiązane konto Tailscale i udostępnia zaawansowane funkcje, w tym Exit Node i Subnet Routes.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"} tworzy szyfrowane wirtualne sieci nakładkowe, które łączą urządzenia w różnych lokalizacjach na całym świecie tak, jakby znajdowały się w tej samej sieci lokalnej.

Comet Q integruje się z ZeroTier, umożliwiając zdalny dostęp przez wirtualną sieć ZeroTier.

Dołącz Comet Q i urządzenie sterujące do tej samej sieci ZeroTier. Następnie wpisz **adres IP ZeroTier** urządzenia Comet Q w przeglądarce na urządzeniu sterującym, aby uzyskać do niego zdalny dostęp bez instalowania aplikacji GLKVM. Szczegóły znajdziesz [tutaj](../../faq/remote_access_via_zerotier.md){target="_blank"}.

Po powiązaniu konsola wyświetla identyfikator sieci ZeroTier i wirtualny adres IP.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"} to platforma sieciowa typu zero trust o otwartym kodzie źródłowym, która umożliwia tworzenie bezpiecznych sieci prywatnych do użytku domowego i firmowego. Jako sieć nakładkowa oparta na WireGuard® zapewnia bezpieczny dostęp do urządzeń w dowolnym miejscu i czasie.

Comet Q ma zintegrowaną obsługę NetBird, dzięki czemu możesz uzyskać do niego zdalny dostęp przez wirtualną sieć NetBird. Ta funkcja została wprowadzona dla Comet Q w firmware v1.10.1.

Powiąż Comet Q i urządzenie sterujące z tym samym kontem NetBird. Następnie wpisz **wirtualny adres IP NetBird** urządzenia Comet Q w przeglądarce na urządzeniu sterującym, aby uzyskać do niego zdalny dostęp bez instalowania aplikacji GLKVM. Szczegóły znajdziesz [tutaj](../../faq/remote_access_via_netbird.md){target="_blank"}.

Po powiązaniu konsola wyświetla wirtualny adres IP NetBird.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## Pomoc {#help}

W konsoli przejdź do **Help**. Tutaj znajdziesz więcej informacji o urządzeniach KVM GL.iNet i dokumentację pomocy, a także wyeksportujesz dzienniki do rozwiązywania problemów.

![Pomoc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## Pasek narzędzi {#toolbar}

W prawym górnym rogu konsoli znajdziesz następujące narzędzia:

- [Zwijanie paska narzędzi](#collapse)
- [Pełny ekran](#fullscreen)
- [Aktualizacja](#upgrade)
- [Statystyki połączenia](#connection-stats)
- [Usługa chmurowa](#cloud-service)
- [Wylogowanie](#logout)

### Zwijanie {#collapse}

Kliknij ikonę strzałki w górę w prawym górnym rogu, aby zwinąć pasek narzędzi.

![Zwijanie paska narzędzi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

Gdy pasek narzędzi jest zwinięty, kliknij strzałkę w dół u góry, aby go rozwinąć.

![Zwijanie paska narzędzi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### Pełny ekran {#fullscreen}

Kliknij ikonę pełnego ekranu (kwadrat) w prawym górnym rogu, aby włączyć tryb pełnoekranowy.

![Tryb pełnoekranowy](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

Aby wyjść z trybu pełnoekranowego, naciśnij i przytrzymaj klawisz **Esc** lub kliknij ikonę wyjścia z pełnego ekranu (siatka) w prawym górnym rogu.

![Tryb pełnoekranowy](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### Aktualizacja {#upgrade}

Kliknij numer wersji oprogramowania układowego w prawym górnym rogu, aby sprawdzić dostępność aktualizacji.

![Aktualizacja oprogramowania układowego](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

W wyświetlonym oknie możesz wykonać aktualizację online, jeśli dostępne jest nowsze oprogramowanie układowe. Możesz też pobrać najnowsze oprogramowanie z [centrum pobierania oprogramowania](https://dl.gl-inet.com/kvm){target="_blank"} i w razie potrzeby wykonać aktualizację lokalną.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow" width=434}

### Statystyki połączenia {#connection-stats}

Sekcja Connection Stats zawiera panel danych, który monitoruje opóźnienia, ich zmienność i inne wskaźniki w czasie rzeczywistym.

Kliknij ikonę listy, aby wyświetlić stan urządzenia i bieżące dane.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_1.png){class="glboxshadow"}

Kliknij ikonę wykresu, aby wyświetlić statystyki, w tym opóźnienia sieciowe, ich zmienność, utratę pakietów, bieżącą liczbę klatek na sekundę i opóźnienie odtwarzania.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_2.png){class="glboxshadow"}

### Usługa chmurowa {#cloud-service}

Chmura KVM GL.iNet umożliwia zdalny dostęp do sterowanego urządzenia. Szczegóły znajdziesz [tutaj](../../faq/remote_access_via_cloud.md){target="_blank"}.

Po powiązaniu Comet Q z chmurą konsola wyświetla stan chmury w następujący sposób.

![Usługa chmurowa](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### Wylogowanie {#logout}

Aby się wylogować, kliknij ikonę Logout.

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/logout.png){class="glboxshadow"}

## Ustawienia {#settings}

W konsoli kliknij ikonę Settings na pasku nawigacji, aby otworzyć poniższą stronę ustawień. Tę funkcję wprowadzono w oprogramowaniu układowym v1.10.1.

- [Urządzenia USB](#usb-devices)
- [Preferencje](#preferences)
- [Sieć](#network)
- [Zabezpieczenia](#security)
- [Chmura](#cloud)
- [System](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings.png){class="glboxshadow"}

### Urządzenia USB {#usb-devices}

Sekcja USB Device umożliwia centralne zarządzanie wszystkimi emulowanymi urządzeniami USB. Na tej stronie możesz włączać i wyłączać wirtualne urządzenia peryferyjne, aby poprawić zgodność ze sterowanym komputerem.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-usb-devices.png){class="glboxshadow"}

- **Microphone**

    Gdy mikrofon jest wyciszony, kliknij Settings, aby dostosować skróty do swoich potrzeb. Naciśnij i przytrzymaj przypisany skrót, aby zacząć mówić. Zwolnienie klawisza ponownie wyciszy mikrofon.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-2.png){class="glboxshadow" width=434}

- **Device Identity**

    Dostosuj lub zmień identyfikację KVM widoczną dla sterowanego urządzenia. EDID i identyfikacja urządzenia pozostają zsynchronizowane: zmiana jednego ustawienia automatycznie aktualizuje drugie, zapewniając prawidłowe rozpoznawanie urządzenia.

    ![device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow" width=350}

### Preferencje {#preferences}

Sekcja Preferences umożliwia zarządzanie ustawieniami Layout Preferences, System Settings i Device Screen.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: w razie potrzeby włącz wyświetlanie paska narzędzi na pełnym ekranie i paska stanu w trybie okienkowym.

- **System Settings**: wybierz tytuł karty przeglądarki (Tab Title), język (Language: chiński, angielski lub japoński), motyw kolorystyczny (Color Mode: Light lub Dark) i strefę czasową (Timezone) odpowiednią dla Twojego regionu.

- **Device Screen**: możesz zarządzać ekranem urządzenia i wyświetlać jego podgląd. Dostępne ustawienia obejmują Time Format i Wallpaper.

### Sieć {#network}

Możesz sprawdzać i zmieniać ustawienia sieciowe Comet Q, takie jak nazwa hosta i adres IP.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname**: możesz zmienić nazwę hosta urządzenia bezpośrednio w konsoli.

- **Wireless**: gdy Comet Q łączy się z siecią Wi-Fi, tutaj są wyświetlane jego adres IP, brama i adres MAC.

    Aby połączyć się z inną siecią Wi-Fi, kliknij **Switch Network** i wybierz sieć z listy dostępnych sieci albo kliknij **Join other network**, aby ręcznie wprowadzić jej dane.

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-1.png){class="glboxshadow" width=500}

    Możesz też użyć **Preset Wi-Fi**, aby zapisać sieć z wyprzedzeniem. Wpisz jej SSID, wybierz typ zabezpieczeń, w razie potrzeby wpisz hasło i kliknij **Save**.

    **Uwaga**: możesz wstępnie skonfigurować tylko jedną sieć. Gdy urządzenie wykryje zapisaną sieć Wi-Fi, połączy się z nią w pierwszej kolejności.

    ![preset wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-2.png){class="glboxshadow" width=500}

### Zabezpieczenia {#security}

Sekcja Security umożliwia zmianę hasła administratora, włączenie uwierzytelniania dwuskładnikowego i dostosowanie certyfikatu TLS.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-security.png){class="glboxshadow"}

- Zmiana hasła administratora

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: włącz uwierzytelnianie dwuskładnikowe, aby chronić konto.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow" width="434"}

- Certyfikat TLS

    Do dostępu przez przeglądarkę system używa fabrycznie zainstalowanego certyfikatu domyślnego. Aby używać własnego certyfikatu TLS, kliknij **Custom** w sekcji TLS Certificate, a następnie prześlij **plik certyfikatu i plik klucza prywatnego**.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow" width=650}

### Chmura {#cloud}

Sekcja Cloud umożliwia zdalny dostęp do urządzenia i zarządzanie nim za pomocą usług chmurowych.

Możesz powiązać urządzenie z chmurą bezpośrednio za pomocą adresu URL. W **More Settings** dostępne są opcje Bind With Code i Download App oraz Disable, jeśli chcesz wyłączyć usługę.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-1.png){class="glboxshadow"}

Po pomyślnym powiązaniu możesz wyświetlić informacje o powiązanym koncie chmurowym. Kliknij **Access Cloud**, aby zarządzać urządzeniami, lub **More Settings**, aby w razie potrzeby wyłączyć usługę albo usunąć powiązanie.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-2.png){class="glboxshadow"}

Te same operacje możesz wykonywać również przez Cloud Service na górnym pasku narzędzi.

### System {#system}

W ustawieniach System możesz skonfigurować następujące elementy:

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-system.png){class="glboxshadow"}

- **System**: kliknij **Reboot**, aby ponownie uruchomić urządzenie, lub **Reset**, aby usunąć bieżącą konfigurację urządzenia i skonfigurować je od nowa.

- **Upgrade**: możesz włączyć Beta Center, aby otrzymywać aktualizacje testowych wersji oprogramowania układowego, lub użyć Local Upgrade, aby ręcznie zainstalować je z pliku lokalnego.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setthing_system_local_upgrade.png){class="glboxshadow" width=434}

- **Help & Support**: opcja Export Log Files pozwala zapisać dzienniki działania urządzenia na potrzeby rozwiązywania problemów i pomocy posprzedażowej. Help Document udostępnia podręczniki użytkownika, odpowiedzi na często zadawane pytania i dokumentację rozwiązywania problemów.
