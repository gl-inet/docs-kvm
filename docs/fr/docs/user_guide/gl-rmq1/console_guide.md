# Guide de la console du Comet Q (GL-RMQ1) {#comet-q-gl-rmq1-console-guide}

**Remarque :** Si vous rencontrez des problèmes avec le Comet Q, consultez les [questions fréquentes sur le Comet Q](faqs.md) pour connaître les limites des fonctionnalités et les étapes de dépannage.

---

## Session {#session}

Dans la console, accédez à **Session**. Cette page de paramètres comprend quatre sections :

- [Vidéo](#video)
- [Audio](#audio)
- [Clavier](#keyboard)
- [Souris](#mouse)

### Vidéo {#video}

Vous pouvez personnaliser les paramètres vidéo dans la console : EDID, qualité vidéo, transmission vidéo et orientation de l’écran.

![video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-video.png){class="glboxshadow"}

- **Type** : sélectionnez le type de votre appareil contrôlé.

    Le système applique automatiquement le mode de souris et les paramètres EDID recommandés pour offrir le meilleur rapport d’affichage et une commande précise. Modifiez cette option si l’appareil n’est pas reconnu correctement ou si vous devez utiliser un type personnalisé.

- **EDID** : abréviation de Extended Display Identification Data, cette fonction sélectionne automatiquement les paramètres d’affichage optimaux.

    Le réglage par défaut convient à la plupart des situations et ne nécessite généralement aucune modification. Consultez [ce guide](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"} pour plus de détails. Si l’écran ne s’actualise pas après une modification de l’EDID, redémarrez l’appareil contrôlé.

- **Transfer** : choisissez la méthode de transmission vidéo entre WebRTC et Direct. WebRTC offre une vidéo fluide et un son stable. Direct offre une faible latence et une vidéo sans perte, mais ne prend pas en charge la transmission audio.

- **Quality** : réglez la qualité vidéo sur Low/Medium/High/Ultra-high/Lossless selon votre environnement réseau et vos besoins en résolution.

- **Orientation** : réglez l’angle de rotation de la console sur 0°/90°/180°/270°.

- **View** : ce paramètre détermine la mise à l’échelle de l’écran lorsque la fenêtre du navigateur est redimensionnée. Options disponibles : Adaptive, Best Picture Quality et Original Pixel.

### Audio {#audio}

Vous pouvez régler les paramètres audio de l’appareil contrôlé.

![audio](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-audio.png){class="glboxshadow"}

- **Speaker** : contrôlez la sortie audio de l’appareil contrôlé, par exemple les sons système ou le son des vidéos.

- **Microphone** : transmettez le son local, par exemple votre voix, de l’appareil de contrôle vers l’appareil distant. Vous pouvez couper le son en un clic et activer le microphone en maintenant un raccourci enfoncé (Press To Speak).

    **Remarque** : vous devez configurer manuellement le raccourci dans les [paramètres](#usb-devices) avant de l’utiliser.

### Clavier {#keyboard}

La section **Keyboard** permet de configurer l’utilisation du clavier sur l’appareil contrôlé.

![keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-keyboard.png){class="glboxshadow"}

- **Bad Link Mode** : relâche immédiatement les touches. Chaque frappe est envoyée sous la forme d’un bref appui suivi d’un relâchement, ce qui évite les touches bloquées ou les saisies répétées involontaires lors du contrôle à distance.

- **Show Virtual Keyboard** : affichez et utilisez le clavier virtuel dans la console.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-show-virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS** : permute les touches Cmd et Ctrl pour assurer la compatibilité du clavier entre les différents systèmes d’exploitation.

### Souris {#mouse}

Vous pouvez régler les paramètres de la souris pour améliorer son utilisation sur l’appareil contrôlé.

![mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/session-mouse.png){class="glboxshadow"}

- **Show Local Cursor** : affichez le curseur de l’appareil actuel à l’écran.

- **Mouse Jiggle** : simule de petits mouvements périodiques de la souris pour empêcher l’appareil contrôlé de se mettre en veille lors d’une inactivité prolongée, par exemple pendant des réunions à distance ou la gestion de serveurs.

- **Scroll Rate** : règle la vitesse de défilement de la molette, ou le nombre de lignes ou d’unités parcourues par rotation, et donc la vitesse à laquelle le contenu défile sur l’appareil distant.

- **Scroll Direction** : détermine si le défilement de la molette vers le haut ou le bas fait défiler le contenu distant dans le même sens (défilement naturel) ou dans le sens opposé (défilement traditionnel).

    Quatre modes sont disponibles : Standard, Vertical Invert, Horizontal Invert et Both Invert.

- **Mouse Mode** : permet de choisir le mode de souris absolue (Absolute Mode) ou relative (Relative Mode) pour un contrôle fluide et précis du curseur dans différentes situations.

    !!! note "Quelle est la différence entre le mode de souris absolue et relative ?"

        - **Relative Mode** : la position de la souris est calculée à partir de ses déplacements, plutôt que de coordonnées fixes à l’écran. Vous devez cliquer dans la fenêtre distante pour contrôler la souris. Le curseur reste capturé dans l’écran distant et ne peut pas en sortir librement. Ce mode offre une meilleure compatibilité avec le BIOS, les systèmes anciens et les appareils embarqués.

        - **Absolute Mode** : la position de la souris correspond à des coordonnées précises à l’écran. Le curseur distant suit le curseur local de manière fluide et précise, ce qui permet de passer librement de l’écran local à l’écran distant. Ce mode convient au contrôle quotidien du bureau et aux opérations précises, bien qu’un léger délai puisse survenir en raison de la transmission réseau.

        Utilisez le mode Absolute pour un contrôle quotidien fluide. Choisissez Relative pour accéder au BIOS, utiliser certains appareils anciens qui ne prennent pas en charge le positionnement absolu ou éviter les déplacements accidentels du curseur.

- **Relative Sensitivity** : ce réglage est disponible lorsque **Mouse Mode** est défini sur Relative.

- **Primary Button** : sélectionnez le bouton gauche ou droit comme bouton principal. Cette fonction a été ajoutée au Comet Q dans le micrologiciel v1.10.1.

## Boîte à outils {#toolbox}

Dans la console, accédez à **Toolbox**. Cette page comprend cinq sections :

- [Presse-papiers](#clipboard)
- [OCR](#ocr)
- [Raccourcis](#shortcut)
- [Wake-on-LAN](#wake-on-lan)
- [Terminal](#terminal)

### Presse-papiers {#clipboard}

Le presse-papiers permet de coller facilement du texte de l’appareil de contrôle sur l’appareil contrôlé, sans transférer de fichiers.

![Presse-papiers de la boîte à outils](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### OCR {#ocr}

L’OCR (reconnaissance optique de caractères) permet de sélectionner une zone de l’écran distant et d’en extraire facilement le texte. Cette fonction a été ajoutée au Comet Q dans le micrologiciel v1.10.1.

Pour l’utiliser, cliquez sur la flèche vers le bas et sélectionnez la langue de reconnaissance souhaitée, par exemple le chinois, l’anglais ou le mode bilingue (Zh/En).

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-ocr.png){class="glboxshadow"}

Cliquez ensuite sur **Capture**. L’écran distant s’assombrit. Tracez un cadre autour du texte à extraire : le système le reconnaît automatiquement. Vous pouvez alors copier le texte reconnu selon vos besoins.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/ocr-copy-text.png){class="glboxshadow"}

Cette fonction permet de récupérer facilement du texte de l’écran distant, c’est-à-dire de l’appareil contrôlé, et de le copier sur l’appareil de contrôle local.

### Raccourcis {#shortcut}

Les raccourcis permettent d’effectuer des actions plus rapidement sans utiliser le clavier virtuel et de gagner du temps dans vos tâches quotidiennes. Cette section regroupe des raccourcis courants.

![Raccourcis de la boîte à outils 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

Cliquez sur **Modify** pour adapter les raccourcis à vos besoins.

![Raccourcis de la boîte à outils 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}

### Wake-on-LAN {#wake-on-lan}

Wake-on-LAN (WOL) est une technologie qui permet d’allumer l’appareil contrôlé à distance ou de le sortir d’un état de faible consommation.

Cliquez sur **Add Device** et choisissez un appareil du même réseau local.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-wake-on-lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-device.png){class="glboxshadow" width=500}

Si l’appareil à ajouter ne figure pas dans la liste, cliquez sur **Add Manually**, puis saisissez son nom et son adresse MAC.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wol-add-manually.png){class="glboxshadow" width=500}

### Terminal {#terminal}

Vous pouvez accéder au terminal de Comet Q pour effectuer des réglages avancés. Cliquez sur **Access**.

![Terminal de la boîte à outils 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

Le terminal GLKVM s’ouvre.

![Terminal de la boîte à outils 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## Supports virtuels {#virtual-media}

Dans la console, accédez à **Virtual Media**. Le Comet Q peut émuler un lecteur USB accessible en lecture et en écriture pour partager et gérer des fichiers entre l’appareil de contrôle et l’appareil contrôlé.

![Supports virtuels](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### Partage de fichiers {#file-sharing}

**Pour partager des fichiers de l’appareil de contrôle vers l’appareil contrôlé, suivez les étapes ci-dessous.**

1. Faites glisser des fichiers dans la zone prévue ou cliquez dessus pour les téléverser depuis votre appareil de contrôle. Vous pouvez également les importer depuis une URL.

    Une fois téléversés, les fichiers s’affichent comme ci-dessous.

    ![Partage de fichiers 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. Cliquez sur **Mount To Remote** -> **File Sharing**.

    ![Partage de fichiers 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. Une fenêtre présente les étapes du partage de fichiers dans la console, comme illustré ci-dessous.

    ![Partage de fichiers 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. Patientez un instant. Un lecteur nommé **« GLKVM »** peut apparaître automatiquement à l’écran. Les fichiers téléversés depuis l’appareil de contrôle vers le Comet Q sont alors partagés avec l’appareil contrôlé. Vous pouvez consulter, déplacer ou supprimer les fichiers de ce lecteur depuis l’appareil contrôlé.

    ![Partage de fichiers 4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **Conseil** : si le lecteur ne s’ouvre pas automatiquement, accédez à **This PC** sur l’appareil contrôlé.

    ![Lecteur GLKVM dans This PC](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}

    Recherchez ensuite le lecteur **GLKVM**. Vous pouvez consulter, déplacer ou supprimer les fichiers qu’il contient.

5. Pour arrêter le partage, cliquez sur **Virtual Media** dans la barre d’outils, puis sur **Stop Sharing**.

    ![Arrêt du partage 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**Pour partager des fichiers de l’appareil contrôlé vers l’appareil de contrôle, suivez les étapes ci-dessous.**

1. Sur l’appareil contrôlé, déplacez ou copiez les fichiers à partager dans le lecteur **GLKVM**.

    Par exemple, un fichier PDF nommé « gl-rm10_datasheet » a été déplacé du Bureau de l’appareil contrôlé vers le lecteur **GLKVM**.

    ![Partage de fichiers 5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}

2. Revenez à la console de Comet Q, cliquez sur **Virtual Media** dans la barre d’outils, puis sur **Stop Sharing**.

    ![Arrêt du partage 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}

3. Le fichier apparaît alors dans **Virtual Media**, comme illustré ci-dessous. Vous pouvez maintenant le télécharger depuis Comet Q vers votre appareil de contrôle.

    ![Partage de fichiers 6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### Formatage du disque {#format-disk}

Vous pouvez formater le disque ou désactiver les supports virtuels en un clic.

![Formatage du disque](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format** : efface toutes les données du disque et réinitialise la structure de son système de fichiers.

- **Disable** : la désactivation des supports virtuels redémarre immédiatement le KVM.

## Centre d’applications {#apps-center}

Dans la console, accédez à **Apps Center** pour retrouver les applications intégrées.

![Centre d’applications](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"} est un service VPN maillé basé sur WireGuard. Il crée des réseaux privés chiffrés de pair à pair entre les appareils, sans redirection de ports ni configuration complexe du pare-feu.

Comet Q intègre Tailscale, ce qui vous permet d’y accéder à distance via le réseau virtuel Tailscale.

Associez Comet Q et votre appareil de contrôle au même compte Tailscale. Vous pourrez alors accéder à distance à votre Comet Q en saisissant son **adresse IP virtuelle Tailscale** dans un navigateur sur l’appareil de contrôle, sans installer l’application GLKVM. Consultez [ce guide](../../faq/remote_access_via_tailscale.md){target="_blank"} pour plus de détails.

Après l’association, la console affiche le compte Tailscale lié et donne accès à des fonctions avancées, notamment Exit Node et Subnet Routes.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"} crée des réseaux virtuels superposés et chiffrés pour relier des appareils répartis dans le monde comme s’ils se trouvaient sur le même réseau local.

Comet Q intègre ZeroTier, ce qui vous permet d’y accéder à distance via le réseau virtuel ZeroTier.

Connectez Comet Q et votre appareil de contrôle au même réseau ZeroTier. Vous pourrez alors accéder à distance à votre Comet Q en saisissant son **adresse IP ZeroTier** dans un navigateur sur l’appareil de contrôle, sans installer l’application GLKVM. Consultez [ce guide](../../faq/remote_access_via_zerotier.md){target="_blank"} pour plus de détails.

Après l’association, la console affiche l’identifiant réseau et l’adresse IP virtuelle ZeroTier.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"} est une plateforme réseau open source fondée sur le modèle Zero Trust, qui permet de créer des réseaux privés sécurisés pour un usage personnel ou professionnel. Ce réseau superposé basé sur WireGuard® vous permet d’accéder à vos appareils en toute sécurité, où que vous soyez et à tout moment.

Comet Q intègre NetBird, ce qui vous permet d’y accéder à distance via le réseau virtuel NetBird. Cette fonction a été ajoutée au Comet Q dans le micrologiciel v1.10.1.

Associez Comet Q et votre appareil de contrôle au même compte NetBird. Vous pourrez alors accéder à distance à votre Comet Q en saisissant son **adresse IP virtuelle NetBird** dans un navigateur sur l’appareil de contrôle, sans installer l’application GLKVM. Consultez [ce guide](../../faq/remote_access_via_netbird.md){target="_blank"} pour plus de détails.

Après l’association, la console affiche l’adresse IP virtuelle NetBird.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## Aide {#help}

Dans la console, accédez à **Help** pour consulter des informations sur les KVM GL.iNet et la documentation d’aide, ainsi que pour exporter les journaux à des fins de dépannage.

![Aide](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## Barre d’outils {#toolbar}

Dans la console, les outils suivants se trouvent dans l’angle supérieur droit :

- [Réduire la barre d’outils](#collapse)
- [Plein écran](#fullscreen)
- [Mise à jour](#upgrade)
- [Statistiques de connexion](#connection-stats)
- [Service cloud](#cloud-service)
- [Déconnexion](#logout)

### Réduction de la barre d’outils {#collapse}

Cliquez sur l’icône de flèche vers le haut dans l’angle supérieur droit pour réduire la barre d’outils.

![Réduction de la barre d’outils](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

Lorsque la barre d’outils est réduite, cliquez sur l’icône de flèche vers le bas en haut de l’écran pour la développer.

![Réduction de la barre d’outils](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### Plein écran {#fullscreen}

Cliquez sur l’icône de plein écran, en forme de carré, dans l’angle supérieur droit pour passer en plein écran.

![Mode plein écran](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

Pour quitter le plein écran, maintenez la touche **Esc** enfoncée ou cliquez sur l’icône de sortie du plein écran, en forme de grille, dans l’angle supérieur droit.

![Mode plein écran](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### Mise à jour {#upgrade}

Cliquez sur la version du micrologiciel dans l’angle supérieur droit pour rechercher des mises à jour.

![Mise à niveau du micrologiciel](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

Dans la fenêtre qui s’ouvre, vous pouvez effectuer une mise à niveau en ligne si une version plus récente du micrologiciel est disponible. Vous pouvez également télécharger le dernier micrologiciel depuis le [centre de téléchargement des micrologiciels](https://dl.gl-inet.com/kvm){target="_blank"}, puis effectuer une mise à niveau locale.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow" width=434}

### Statistiques de connexion {#connection-stats}

La section **Connection Stats** comprend un tableau de bord qui suit la latence, la gigue et d’autres mesures en temps réel.

Cliquez sur l’icône de liste pour afficher l’état de l’appareil et les données en temps réel.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_1.png){class="glboxshadow"}

Cliquez sur l’icône de graphique pour consulter les statistiques : latence réseau, gigue réseau, taux de perte de paquets, fréquence d’images en temps réel et délai de lecture.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/data_dashboard_2.png){class="glboxshadow"}

### Service cloud {#cloud-service}

GL.iNet KVM Cloud vous permet d’accéder à l’appareil contrôlé à distance. Consultez [ce guide](../../faq/remote_access_via_cloud.md){target="_blank"} pour plus de détails.

Une fois votre Comet Q associé au cloud, la console affiche l’état du service cloud comme ci-dessous.

![Service Cloud](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### Déconnexion {#logout}

Pour vous déconnecter, cliquez sur l’icône **Logout**.

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/logout.png){class="glboxshadow"}

## Paramètres {#settings}

Dans la console, cliquez sur l’icône **Settings** dans la barre de navigation pour ouvrir la page de paramètres ci-dessous. Cette fonction a été introduite dans le micrologiciel v1.10.1.

- [Périphériques USB](#usb-devices)
- [Préférences](#preferences)
- [Réseau](#network)
- [Sécurité](#security)
- [Cloud](#cloud)
- [Système](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings.png){class="glboxshadow"}

### Périphériques USB {#usb-devices}

La section **USB Device** centralise la gestion de tous les périphériques USB émulés. Vous pouvez y activer ou désactiver les périphériques virtuels pour améliorer la compatibilité avec l’hôte contrôlé.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-usb-devices.png){class="glboxshadow"}

- **Microphone**

    Lorsque le microphone est coupé, cliquez sur **Settings** pour personnaliser les raccourcis selon vos habitudes. Maintenez le raccourci attribué enfoncé pour parler ; relâchez-le pour couper à nouveau le microphone.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-microphone-2.png){class="glboxshadow" width=434}

- **Device Identity**

    Personnalisez ou modifiez l’identité du KVM reconnue par l’appareil contrôlé. L’EDID et l’identification de l’appareil restent synchronisés : toute modification de l’un met automatiquement à jour l’autre pour garantir une reconnaissance correcte de l’appareil.

    ![device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow" width=350}

### Préférences {#preferences}

La section **Preferences** permet de gérer les paramètres **Layout Preferences**, **System Settings** et **Device Screen**.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences** : choisissez d’afficher la barre d’outils en plein écran et la barre d’état en mode fenêtré selon vos besoins.

- **System Settings** : personnalisez le titre de l’onglet du navigateur (Tab Title), la langue (Language : chinois, anglais ou japonais), le mode de couleur (Color Mode : Light ou Dark) et le fuseau horaire (Timezone) selon votre région.

- **Device Screen** : gérez l’écran de l’appareil et affichez son aperçu. Les réglages disponibles comprennent Time Format et Wallpaper.

### Réseau {#network}

Vous pouvez consulter et modifier les paramètres réseau de Comet Q, notamment son nom d’hôte et son adresse IP.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname** : modifiez le nom d’hôte de l’appareil directement dans la console.

- **Wireless** : lorsque Comet Q est connecté à un réseau Wi-Fi, son adresse IP, sa passerelle et son adresse MAC s’affichent ici.

    Pour vous connecter à un autre réseau Wi-Fi, cliquez sur **Switch Network** et sélectionnez un réseau dans la liste des réseaux disponibles, ou cliquez sur **Join other network** pour saisir manuellement les paramètres du réseau.

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-1.png){class="glboxshadow" width=500}

    Vous pouvez également utiliser **Preset Wi-Fi** pour enregistrer un réseau à l’avance. Saisissez son SSID, sélectionnez le type de sécurité, saisissez le mot de passe si nécessaire, puis cliquez sur **Save**.

    **Remarque** : un seul réseau peut être prédéfini. Lorsque l’appareil détecte le réseau Wi-Fi prédéfini, il s’y connecte en priorité.

    ![preset wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/switch-network-2.png){class="glboxshadow" width=500}

### Sécurité {#security}

La section **Security** permet de modifier le mot de passe administrateur, d’activer l’authentification à deux facteurs et de personnaliser le certificat TLS.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-security.png){class="glboxshadow"}

- Modifier le mot de passe administrateur

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/change-password.png){class="glboxshadow" width="434"}

- 2FA : activez l’authentification à deux facteurs pour protéger votre compte.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow" width="434"}

- Certificat TLS

    Le système utilise le certificat par défaut préinstallé pour l’accès depuis un navigateur. Pour utiliser un certificat TLS personnalisé, cliquez sur **Custom** dans **TLS Certificate**, puis téléversez votre **fichier de certificat et votre fichier de clé privée**.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow" width=650}

### Cloud {#cloud}

La section **Cloud** permet d’accéder à votre appareil et de le gérer à distance via les services cloud.

Vous pouvez associer directement votre appareil au cloud via une URL. **More Settings** propose les options Bind With Code et Download App, ainsi que Disable si nécessaire.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-1.png){class="glboxshadow"}

Une fois l’association effectuée, les informations du compte cloud associé s’affichent. Cliquez sur **Access Cloud** pour gérer les appareils ou sur **More Settings** pour désactiver le service ou supprimer l’association selon vos besoins.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-cloud-2.png){class="glboxshadow"}

Vous pouvez également effectuer ces opérations depuis **Cloud Service** dans la barre d’outils supérieure.

### Système {#system}

Les paramètres **System** permettent de configurer les éléments suivants :

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setting-system.png){class="glboxshadow"}

- **System** : cliquez sur **Reboot** pour redémarrer l’appareil ou sur **Reset** pour effacer sa configuration actuelle et le configurer à nouveau.

- **Upgrade** : activez Beta Center pour recevoir les versions bêta du micrologiciel ou utilisez Local Upgrade pour installer manuellement une mise à jour à partir d’un fichier local.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/setthing_system_local_upgrade.png){class="glboxshadow" width=434}

- **Help & Support** : Export Log Files permet d’enregistrer les journaux de fonctionnement de l’appareil pour le dépannage et le service après-vente. Help Document donne accès aux guides d’utilisation, aux FAQ et à la documentation de dépannage.
