# Accéder au KVM à distance via Tailscale {#how-to-access-kvm-remotely-via-tailscale}

Le KVM GL.iNet intègre Tailscale : vous pouvez l’associer au réseau virtuel Tailscale pour y accéder à distance, sans installer l’application GLKVM ni utiliser le service Cloud. Cette méthode est particulièrement utile si votre appareil de contrôle ne fonctionne pas sous Windows, macOS, Android ou iOS, et ne peut donc pas installer l’application GLKVM, ou si vous ne souhaitez pas utiliser cette application ni le service Cloud.

Suivez ces étapes pour accéder à distance à votre KVM GL.iNet via Tailscale.

## Associer le KVM à Tailscale {#bind-kvm-to-tailscale}

**Avant de commencer, connectez votre KVM et l’appareil de contrôle au même réseau local.**

1. Ouvrez un navigateur sur l’appareil de contrôle. Chrome ou Edge est recommandé pour une meilleure compatibilité.

2. Connectez-vous localement à la console de votre KVM à l’aide de son nom de domaine ou de son adresse IP. Cet exemple utilise le nom de domaine par défaut.

    Saisissez `glkvm.local` dans la barre d’adresse. La page de connexion GLKVM s’affiche. Saisissez votre mot de passe administrateur.

    ![Accès local par nom de domaine](https://static.gl-inet.com/docs/kvm/faq/local_access_controlled_device_via_browser/local_access_domain_1.png){class="glboxshadow"}

3. Après la connexion, accédez à **Apps Center** -> **Tailscale**. Activez Tailscale et cliquez sur **Bind Device**.

    ![Activation de Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enable_tailscale.png){class="glboxshadow"}

4. La page de connexion Tailscale s’affiche. Saisissez votre adresse e-mail pour vous connecter.

    ![Connexion à Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

5. Après la connexion, un message indique que vous êtes sur le point de connecter l’appareil glkvm à votre tailnet. Cliquez sur **Connect**.

    ![Connexion du KVM au tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_kvm_to_tailscale.png){class="glboxshadow"}

    Votre appareil KVM est alors associé à votre tailnet.

    ![Association du KVM réussie](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_kvm_successful.png){class="glboxshadow"}

6. Vous êtes redirigé vers la console Tailscale, où un appareil nommé **glkvm** apparaît sous **Machines**.

    ![Console Tailscale 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_1.png){class="glboxshadow"}

## Associer l’appareil de contrôle {#bind-the-controlling-device}

L’exemple ci-dessous montre comment associer un ordinateur portable Windows, utilisé comme appareil de contrôle, au réseau Tailscale.

1. Installez Tailscale sur votre ordinateur portable depuis [cette page](https://tailscale.com/download){target="_blank"}.

2. Lancez Tailscale sur l’ordinateur portable et connectez-vous avec la même adresse e-mail.

    ![Connexion à Tailscale](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/log_in_tailscale.png){class="glboxshadow"}

3. Après la connexion, un message indique que vous êtes sur le point de connecter l’ordinateur portable, c’est-à-dire l’appareil de contrôle, à votre tailnet. Cliquez sur **Connect**.

    ![Connexion de l’ordinateur au tailnet](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/connect_pc_to_tailscale.png){class="glboxshadow"}

    Votre ordinateur portable est alors associé à votre tailnet.

    ![Association de l’ordinateur réussie](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/bind_pc_successful.png){class="glboxshadow"}

4. Vous êtes redirigé vers la console Tailscale, où l’appareil de contrôle apparaît également sous **Machines**.

    ![Console Tailscale 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale_panel_2.png){class="glboxshadow"}

## Accès à distance via Tailscale {#remote-access-via-tailscale}

Dans la console Tailscale, cliquez sur l’**Address** de glkvm (`100.104.185.26` dans cet exemple).

![Récupération de l’adresse IP virtuelle](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/get_vitual_ip.png){class="glboxshadow"}

Quatre valeurs s’affichent :

- glkvm (nom de l’appareil)
- glkvm.tail1fd0.ts.net (nom de domaine attribué par Tailscale)
- fd7a:115c:a1e0:301:b92f (adresse IPv6 virtuelle)
- 100.104.185.26 (adresse IPv4 virtuelle).

Ces valeurs sont attribuées par Tailscale pour identifier l’appareil et permettre les communications sur le réseau virtuel. Vous pouvez accéder à distance à votre KVM à l’aide du nom de domaine attribué par Tailscale, de l’adresse IPv4 virtuelle ou de l’adresse IPv6 virtuelle.

Prenons l’exemple de l’adresse IPv4 virtuelle.

1. Copiez l’adresse IPv4 virtuelle de votre appareil KVM.

2. Ouvrez un nouvel onglet et collez l’adresse IP dans la barre d’adresse.

    ![Accès par l’adresse IP virtuelle](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/enter_vitual_ip.png){class="glboxshadow"}

    Une erreur de confidentialité peut apparaître. [Pourquoi cette erreur de confidentialité s’affiche-t-elle ?](privacy_error_from_your_browser.md){target="_blank"}

    ![Erreur de confidentialité dans le navigateur](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/privacy_error.png){class="glboxshadow"}

    Cliquez sur **Advanced**, puis sur **Proceed to 100.104.185.26**. La page de connexion GLKVM s’affiche.

    ![Poursuite de la connexion](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/proceed.png){class="glboxshadow"}

3. Saisissez votre mot de passe administrateur pour vous connecter. Vous pouvez maintenant accéder à votre KVM GL.iNet et à l’appareil contrôlé via l’adresse IP virtuelle Tailscale.

    ![Accès à distance établi](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/remote_access_via_tailscale.png){class="glboxshadow"}

## Configurer le KVM comme nœud de sortie {#set-up-kvm-as-an-exit-node}

Lorsque vous accédez à votre KVM à distance via Tailscale, vous pouvez également configurer le KVM comme **nœud de sortie** pour acheminer le trafic Internet de votre appareil de contrôle via le réseau du KVM. Cette configuration n’est pas nécessaire si vous souhaitez uniquement accéder à distance à la console du KVM via Tailscale.

Suivez les étapes ci-dessous pour configurer **glkvm** comme nœud de sortie Tailscale. Dans cet exemple, nous utilisons un ordinateur portable comme appareil de contrôle.

Avant de commencer, assurez-vous que votre KVM et votre ordinateur portable sont connectés au même réseau Tailscale et que le KVM est connecté à Internet.

1. Connectez-vous à la console de votre KVM et accédez à **Apps Center** -> **Tailscale**. Cochez la case **Run** à côté de **Exit Node**.

    ![Nœud de sortie 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-1.png){class="glboxshadow"}

2. Ouvrez la [console d’administration Tailscale](https://login.tailscale.com/admin/machines) et repérez votre KVM dans la liste des appareils. Une étiquette **Exit Node** doit apparaître sous son nom.

    ![Nœud de sortie 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-2.png){class="glboxshadow"}

    Cliquez sur l’icône à trois points à droite et sélectionnez **Edit exit node**.

    ![Nœud de sortie 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-3.png){class="glboxshadow"}

    Sélectionnez **Allow exit node routing for glkvm**, puis cliquez sur **Save**.

    ![Nœud de sortie 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-4.png){class="glboxshadow"}

    Une fois les modifications appliquées, l’étiquette **Exit Node** sous le nom de l’appareil **glkvm** devient bleue.

    ![Nœud de sortie 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-5.png){class="glboxshadow"}

3. Sélectionnez glkvm comme nœud de sortie pour votre ordinateur portable.

    Lancez Tailscale sur votre ordinateur portable. L’icône Tailscale apparaît dans la zone de notification, en bas à droite.

    Faites un clic droit sur l’icône, cliquez sur **Exit nodes** et sélectionnez glkvm.

    ![Nœud de sortie 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/exit-node-6.png){class="glboxshadow" width=500}

    Tout le trafic Internet de votre ordinateur portable passe désormais par glkvm.

4. Testez la connectivité.

    1. Sur votre ordinateur portable, ouvrez un navigateur et consultez [ipcheck.ing](https://ipcheck.ing/) ou un autre site de vérification d’adresse IP. La page affiche l’adresse IP publique de votre nœud de sortie Tailscale, ce qui confirme que l’ordinateur portable accède à Internet via ce nœud de sortie (glkvm situé à Hong Kong dans cet exemple).

        ![Test de connectivité 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-1.png){class="glboxshadow" width=600}

    2. Appuyez sur `Win+R`, saisissez `cmd`, puis appuyez sur Entrée pour ouvrir l’invite de commandes. Exécutez ensuite `tracert google.com` pour tracer l’itinéraire vers Google. Dans cet exemple, le premier saut est glkvm, ce qui indique que le trafic de test passe par le nœud de sortie KVM.

        ![Test de connectivité 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-2.png){class="glboxshadow"}

    3. Déconnectez le nœud de sortie pour effectuer un test comparatif.

        Faites un clic droit sur l’icône Tailscale dans la zone de notification, en bas à droite, cliquez sur **Exit nodes** et sélectionnez **None** pour cesser d’utiliser le nœud de sortie.

        ![Test de connectivité 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-3.png){class="glboxshadow" width=500}

        Ouvrez un nouvel onglet du navigateur et consultez [ipcheck.ing](https://ipcheck.ing/) ou un autre service de vérification d’adresse IP. La page affiche désormais votre adresse IP publique locale, ce qui confirme que votre ordinateur portable accède à Internet via votre connexion locale (à Bogotá dans cet exemple).

        ![Test de connectivité 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/test-connectivity-4.png){class="glboxshadow" width=600}

Pour plus d’informations, consultez [Nœuds de sortie (acheminer tout le trafic)](https://tailscale.com/docs/features/exit-nodes).

??? note "Que faire si je ne peux plus accéder à Internet après avoir sélectionné le KVM comme nœud de sortie ?"

    Si les sites Web ne se chargent plus après avoir sélectionné votre KVM comme nœud de sortie, il peut s’agir d’un problème de résolution DNS.

    Ouvrez l’application Tailscale sur l’ordinateur portable, accédez à **Settings** et désactivez **Tailscale DNS**.

    ![Paramètres Tailscale 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/tailscale-settings.png){class="glboxshadow"}

    Essayez à nouveau d’ouvrir un site Web. La désactivation de **Tailscale DNS** ne désactive pas le nœud de sortie.

## Configurer les routes de sous-réseau {#set-up-subnet-routes}

Lorsque vous accédez à votre KVM à distance via Tailscale, vous pouvez également activer les **routes de sous-réseau** pour accéder à d’autres appareils du réseau local du KVM, même si Tailscale n’y est pas installé. Cette configuration n’est pas nécessaire si vous souhaitez uniquement accéder à distance à la console du KVM via Tailscale.

Dans cet exemple, le KVM est connecté à un routeur Flint 3 (GL-BE9300) sur le sous-réseau `192.168.8.0/24`, et nous utilisons un ordinateur portable comme appareil de contrôle.

Avant de commencer, assurez-vous que votre KVM et votre ordinateur portable sont connectés au même réseau Tailscale.

1. Connectez-vous à la console de votre KVM et accédez à **Apps Center** -> **Tailscale**. Cochez la case **Run** à côté de **Subnet Routes**.

    ![Sous-réseau 1](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-1.png){class="glboxshadow"}

    Vérifiez que le sous-réseau affiché correspond au réseau local auquel vous souhaitez accéder (`192.168.8.0/24` dans cet exemple).

2. Ouvrez la [console d’administration Tailscale](https://login.tailscale.com/admin/machines) et repérez votre KVM dans la liste des appareils.

    ![Sous-réseau 2](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-2.png){class="glboxshadow"}

    Cliquez sur l’icône à trois points à droite et sélectionnez **Edit subnet routes**.

    ![Sous-réseau 3](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-3.png){class="glboxshadow"}

    Sélectionnez le sous-réseau auquel vous souhaitez accéder, puis cliquez sur **Save** pour l’approuver.

    ![Sous-réseau 4](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-4.png){class="glboxshadow"}

    Une fois les modifications appliquées, l’étiquette **Subnets** sous le nom de l’appareil **glkvm** devient bleue.

    ![Sous-réseau 5](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-5.png){class="glboxshadow"}

3. Sur votre ordinateur portable, ouvrez un navigateur et accédez à `http://192.168.8.1`. Si le panneau d’administration Web du Flint 3 se charge, vous avez bien accédé au routeur via la route de sous-réseau du KVM.

    Pour accéder à d’autres appareils du sous-réseau annoncé, utilisez leurs adresses IP locales et les ports de service appropriés. Les appareils cibles doivent autoriser l’accès à ces services.

    ![Sous-réseau 6](https://static.gl-inet.com/docs/kvm/faq/remote_access_controlled_device_via_tailscale/subnet-6.png){class="glboxshadow"}

---

Vous avez d’autres questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
