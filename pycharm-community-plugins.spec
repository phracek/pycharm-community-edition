# setting some global constants
%global appname pycharm-community
%global plugins_dir plugins

# disable debuginfo subpackage
%global debug_package %{nil}

# Disable build-id symlinks to avoid conflicts
%global _build_id_links none
# don't strip bundled binaries
%global __strip /bin/true
# dont repack jars
%global __jar_repack %{nil}
# disable rpath checks
%define __brp_check_rpaths %{nil}
# do not bytecompile python scripts
%global __os_install_post %(echo '%{__os_install_post}' | sed -e 's!/usr/lib[^[:space:]]*/brp-python-bytecompile[[:space:]].*$!!g')
# do not automatically detect and export provides and dependencies on bundled libraries and executables
%global __provides_exclude_from %{_javadir}/%{appname}/%{plugins_dir}/.*
%global __requires_exclude_from %{_javadir}/%{appname}/%{plugins_dir}/.*

# https://plugins.jetbrains.com/plugin/8183-gitlink/versions
%global repmapper_version 5.0.2
%global repmapper_id 1208975
%global repmapper_name GitLink
%global repmapper_archive %{repmapper_name}-%{repmapper_version}

# https://plugins.jetbrains.com/plugin/12552-rpm-spec-file/versions
%global rpm_spec_file_version 2.3.0
%global rpm_spec_file_id 810018
%global rpm_spec_file_name intellij-rpmspec
%global rpm_spec_file_archive %{rpm_spec_file_name}-%{rpm_spec_file_version}

# https://plugins.jetbrains.com/plugin/7724-docker/versions
%global docker_integration_version 263.9005.32
%global docker_integration_id 1235470
%global docker_integration_name clouds-docker-impl
%global docker_integration_archive %{docker_integration_name}-%{docker_integration_version}

# https://plugins.jetbrains.com/plugin/164-ideavim/versions
%global ideavim_version 2.50.0
%global ideavim_id 1239039
%global ideavim_name IdeaVIM
%global ideavim_archive %{ideavim_name}-%{ideavim_version}

# https://plugins.jetbrains.com/plugin/6981-ini/versions
%global ini_version 263.7307.112
%global ini_id 1207332
%global ini_name ini
%global ini_archive %{ini_name}-%{ini_version}

# https://plugins.jetbrains.com/plugin/7566-settings-repository/versions
%global settings_repository_version 263.7307.200
%global settings_repository_id 1212237
%global settings_repository_name settingsRepository
%global settings_repository_archive %{settings_repository_name}-%{settings_repository_version}

# https://plugins.jetbrains.com/plugin/7495--ignore/versions
%global ignore_plugin_version 4.5.7
%global ignore_plugin_id 936603
%global ignore_plugin_name ignore
%global ignore_plugin_archive ignore-%{ignore_plugin_version}

# https://plugins.jetbrains.com/plugin/9525--env-files/versions
%global env_files_version 263.9005.85
%global env_files_id 1238678
%global env_files_name dotenv
%global env_files_archive %{env_files_name}-%{env_files_version}

Name:          %{appname}-plugins
Version:       2026.3.2
Release:       1%{?dist}

Summary:       Plugins for intelligent Python IDE
License:       Apache-2.0
URL:           http://www.jetbrains.com/pycharm/

Source0:       https://github.com/phracek/pycharm-community-edition/raw/master/copr-workaround.tar.xz
Source1:       https://plugins.jetbrains.com/files/8183/%{repmapper_id}/%{repmapper_archive}.zip#/%{repmapper_name}-%{repmapper_version}.zip
Source2:       https://plugins.jetbrains.com/files/12552/%{rpm_spec_file_id}/%{rpm_spec_file_archive}.zip#/%{rpm_spec_file_name}-%{rpm_spec_file_version}.zip
Source3:       https://plugins.jetbrains.com/files/7724/%{docker_integration_id}/%{docker_integration_archive}.zip#/%{docker_integration_name}-%{docker_integration_version}.zip
Source4:       https://plugins.jetbrains.com/files/164/%{ideavim_id}/%{ideavim_archive}.zip#/%{ideavim_name}-%{ideavim_version}.zip
Source5:       https://plugins.jetbrains.com/files/6981/%{ini_id}/%{ini_archive}.zip#/%{ini_name}-%{ini_version}.zip
Source6:       https://plugins.jetbrains.com/files/7566/%{settings_repository_id}/%{settings_repository_archive}.zip#/%{settings_repository_name}-%{settings_repository_version}.zip
Source7:       https://plugins.jetbrains.com/files/7495/%{ignore_plugin_id}/%{ignore_plugin_archive}.zip#/%{ignore_plugin_name}-%{ignore_plugin_version}.zip
Source8:       https://plugins.jetbrains.com/files/9525/%{env_files_id}/%{env_files_archive}.zip#/%{env_files_name}-%{env_files_version}.zip

%if 0%{?rhel} && 0%{?rhel} <= 7
BuildRequires: javapackages-tools
%else
BuildRequires: javapackages-filesystem
%endif

Requires:      %{appname}%{?_isa} = %{?epoch:%{epoch}:}%{version}

ExclusiveArch: x86_64

%description
Intelligent Python IDE contains several plugins. This package
contains plugins like RemoteRepositoryMapper, GoLang, SPEC,
Idea Markdown, Intellij Ansible, GitLab integration plugin, etc.

%prep
%setup -q -c -n %{appname}-%{version} -T
%setup -q -n %{appname}-%{version} -D -T -a 1
%setup -q -n %{appname}-%{version} -D -T -a 2
%setup -q -n %{appname}-%{version} -D -T -a 3
%setup -q -n %{appname}-%{version} -D -T -a 4
%setup -q -n %{appname}-%{version} -D -T -a 5
%setup -q -n %{appname}-%{version} -D -T -a 6
%setup -q -n %{appname}-%{version} -D -T -a 7
%setup -q -n %{appname}-%{version} -D -T -a 8

%install
mkdir -p %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}

# Move all plugins to /usr/share/java/pycharm-community/plugins directory
cp -arf ./%{repmapper_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{rpm_spec_file_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{docker_integration_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{ideavim_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{ini_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{settings_repository_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{ignore_plugin_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/
cp -arf ./%{env_files_name} %{buildroot}%{_javadir}/%{appname}/%{plugins_dir}/

%post
# PyCharm only recognizes plugins that are included in plugin-classpath.txt
# Absence of plugin-classpath.txt, makes PyCharm to recognize all plugins on /usr/share/java/pycharm-community/plugins
%{__mv} %{_javadir}/%{appname}/%{plugins_dir}/plugin-classpath.txt %{_javadir}/%{appname}/%{plugins_dir}/plugin-classpath.txt.old

%postun
# Restore plugin-classpath.txt when package uninstalled.
if [ "$1" = 0 ]; then
    %{__mv} %{_javadir}/%{appname}/%{plugins_dir}/plugin-classpath.txt.old %{_javadir}/%{appname}/%{plugins_dir}/plugin-classpath.txt
fi

%files
%{_javadir}/%{appname}/%{plugins_dir}/%{repmapper_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{rpm_spec_file_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{docker_integration_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{ideavim_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{ini_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{settings_repository_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{ignore_plugin_name}
%{_javadir}/%{appname}/%{plugins_dir}/%{env_files_name}

%changelog
* Fri Dec 18 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.3.2-1
- Fix restoring plugin-classpath.txt on package upgrade.
- Docker from 263.8311.42 to 263.9005.32.
- IdeaVim from 2.49.1 to 2.50.0.
- .env files from 263.8311.214 to 263.9005.85.

* Mon Dec 07 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.3.1-1
- Docker from 263.7307.215 to 263.8311.42.
- IdeaVim from 2.49.0 to 2.49.1.
- .env files from 263.7307.329 to 263.8311.214.
- Removed JetBrains AI Assistant due its deprecation on January 8, 2027.

* Thu Nov 19 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.3.0.1-1
- Docker from 263.7307.117 to 263.7307.215.
- IdeaVim from 2.48.1 to 2.49.0.
- .env files from 263.7307.209 to 263.7307.329.
- JetBrains AI Assistant from 263.7307.206 to 263.7307.328.

* Thu Nov 5 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.3-1
- GitLink from 5.0.1 to 5.0.2.
- Docker from 262.10968.76 to 263.7307.117.
- IdeaVim from 2.46.2 to 2.48.1.
- Ini from 262.8665.176 to 263.7307.112.
- Settings Repository from 262.8665.173 to 263.7307.200.
- .env files from 262.10968.117 to 263.7307.209.
- JetBrains AI Assistant from 262.10968.97 to 263.7307.206.

* Tue Sep 22 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.2.3-1
- Docker from 262.10315.77 to 262.10968.76.
- .env files from 262.10315.174 to 262.10968.117.
- JetBrains AI Assistant from 262.10315.174 to 262.10968.97.

* Tue Sep 08 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.2.2-1
- GitLink from 4.5.4 to 5.0.1.
- Docker from 262.8665.185 to 262.10315.77.
- IdeaVim from 2.44.1 to 2.46.2.
- .env files from 262.8665.369 to 262.10315.174.
- JetBrains AI Assistant from 262.8665.344 to 262.10315.174.

* Tue Jul 28 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.2.0.1-1
- IdeaVim from 2.44.0 to 2.44.1.
- .env files from 262.8665.309 to 262.8665.369.
- JetBrains AI Assistant from 262.8665.309 to 262.8665.344.

* Tue Jul 21 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.2-1
- Docker from 261.26222.24 to 262.8665.185.
- IdeaVim from 2.42.0 to 2.44.0.
- Ini from 261.22158.185 to 262.8665.176.
- Settings Repository from 261.23567.71 to 262.8665.173.
- .env files from 261.26222.68 to 262.8665.309.
- JetBrains AI Assistant from 261.26222.68 to 262.8665.309.

* Fri Jul 03 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.1.4-1
- Docker from 261.24374.91 to 261.26222.24.
- IdeaVim from 2.37.0 to 2.42.0.
- .env files from 261.24374.154 to 261.26222.68.
- JetBrains AI Assistant from 261.24374.208 to 261.26222.68.

* Sun Jun 07 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2026.1.2-1
- GitLink from 4.5.3 to 4.5.4.
- Docker from 253.31033.21 to 261.24374.91.
- IdeaVim from 2.29.0 to 2.37.0.
- Ini from 253.28294.259 to 261.22158.185.
- Settings Repository from 253.28294.218 to 261.23567.71.
- .env files from 253.31033.143 to 261.24374.154.
- JetBrains AI Assistant from 253.31033.139 to 261.24374.208.

* Sat Feb 21 2026 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.3.3-1
- Docker from 253.29346.125 to 253.31033.21.
- IdeaVim from 2.28.0 to 2.29.0.
- .ignore from 4.5.6 to 4.5.7.
- .env files from 253.29346.142 to 253.31033.143.
- JetBrains AI Assistant from 253.29346.151 to 253.31033.139.

* Sat Dec 20 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.3.1-1
- Docker from 252.27397.129 to 253.29346.125.
- IdeaVim from 2.27.2 to 2.28.0.
- Ini from 252.27397.129 to 253.28294.259.
- Settings Repository from 252.23892.201 to 253.28294.218.
- .env files from 252.23892.201 to 253.29346.142.
- JetBrains AI Assistant from 252.27397.130 to 253.29346.151.

* Fri Oct 31 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.2.4-1
- Docker from 252.26830.99 to 252.27397.129.
- Ini from 252.26830.99 to 252.27397.129.
- JetBrains AI Assistant from 252.26830.99 to 252.27397.130.

* Fri Oct 03 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.2.3-1
- GitLink from 4.5.2 to 4.5.3.
- Docker from 252.23892.515 to 252.26830.99.
- Ini from 252.23892.449 to 252.26830.99.
- JetBrains AI Assistant from 252.23892.530 to 252.26830.99.

* Mon Aug 25 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.2.0.1-1
- Docker from 252.23892.419 to 252.23892.515.
- IdeaVim from 2.26.0 to 2.27.2.
- Ini from 252.23892.419 to 252.23892.449.
- JetBrains AI Assistant from 252.23892.419 to 252.23892.530.
- Remove YAML/Ansible support. Since the last supported PyCharm version is 2022.1.4.

* Tue Aug 05 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.2-1
- RPM SPEC File from 2.2.0 to 2.3.0.
- Docker from 251.26927.70 to 252.23892.419.
- Ini from 251.26927.70 to 252.23892.419.
- Settings Repository from 251.25410.28 to 252.23892.201.
- .env files from 251.23774.318 to 252.23892.201.
- JetBrains AI Assistant from 251.26094.80.26 to 252.23892.419.

* Tue Jul 22 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.1.3.1-1
- Docker from 251.25410.67 to 251.26927.70.
- IdeaVim from 2.24.0 to 2.26.0.
- Ini from 251.25410.24 to 251.26927.70.
- JetBrains AI Assistant from 251.23774.42.28.7 to 251.26094.80.26.

* Mon May 19 2025 Elkhan Mammadli <elkhan.mammadli@protonmail.com> - 2025.1.1-1
- Docker from 251.23774.426 to 251.25410.67.
- IdeaVim from 2.22.0 to 2.24.0.
- Ini from 251.23774.318 to 251.25410.24.
- Settings Repository from 251.23774.318 to 251.25410.28.
- JetBrains AI Assistant from 251.23774.42.28.2 to 251.23774.42.28.7.

* Tue Apr 22 2025 Petr Hracek <phracek@redhat.com> - 2025.1-4
- Fix the archive typo in env-files and JetBrains AI Assistant

* Tue Apr 22 2025 Petr Hracek <phracek@redhat.com> - 2025.1-3
- Fix typo in env-files definition

* Tue Apr 22 2025 Petr Hracek <phracek@redhat.com> - 2025.1-2
- Added plugin env-files
- Added plugin JetBrains AI Assistant

* Mon Dec 02 2024 Petr Hracek <phracek@redhat.com> - 2024.3-4
- Fix changelog

* Mon Dec 02 2024 Petr Hracek <phracek@redhat.com> - 2024.3-3
- add global debug_package directive

* Mon Dec 02 2024 Petr Hracek <phracek@redhat.com> - 2024.3-2
- Fix plugins

* Mon Dec 02 2024 Petr Hracek <phracek@redhat.com> - 2024.3-1
- Update plugins to latest supported release
- Rust is deprecated

* Mon Mar 04 2024 Petr Hracek <phracek@redhat.com> - 2023.3.3-4
- Fix import sources for ppc64le

* Mon Mar 04 2024 Petr Hracek <phracek@redhat.com> - 2023.3.3-3
- Add support for ppc64le

* Mon Feb 26 2024 Petr Hracek <phracek@redhat.com> - 2023.3.3-2
- Fix typo in changelog

* Mon Feb 26 2024 Petr Hracek <phracek@redhat.com> - 2023.3.3-1
- Updated plugins to latest supported releases.

* Thu Jul 13 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2023.1.4-1
- Updated plugins to latest supported releases.

* Thu Jun 22 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2023.1.3-1
- Updated plugins to latest supported releases.

* Tue May 23 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2023.1.2-1
- Updated plugins to latest supported releases.

* Tue Apr 04 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2023.1-2
- Fixed dependency issue on EPEL.

* Fri Mar 31 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2023.1-1
- Updated plugins to latest supported releases.
- Removed GitToolBox plugin (requires a paid subscription now).
- Added Settings Repository plugin.

* Tue Mar 14 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.3.3-1
- Updated plugins to latest supported releases.

* Sat Feb 04 2023 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.3.2-1
- Updated plugins to latest supported releases.

* Thu Dec 29 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.3.1-1
- Updated plugins to latest supported releases.

* Fri Dec 02 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.3-1
- Updated plugins to latest supported releases.

* Sat Oct 15 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.2.3-1
- Updated plugins to latest supported releases.

* Sat Sep 17 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.2.2-1
- Updated plugins to latest supported releases.

* Tue Aug 23 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.2.1-1
- Updated plugins to latest supported releases.

* Tue Jul 26 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.1.4-1
- Updated to latest snapshot.

* Thu Jun 23 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.1.3-1
- Updated plugins to latest supported releases.

* Thu Jun 02 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.1.2-1
- Updated plugins to latest supported releases.

* Thu May 12 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.1.1-1
- Updated plugins to latest supported releases.
- Removed no longer supported by upstream plugins.

* Wed Apr 20 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2022.1-1
- Updated plugins to latest supported releases.

* Wed Mar 23 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.3.3-3
- Rebuilt.

* Wed Mar 23 2022 Petr Hracek <phracek@redhat.com> - 2021.3.3-2
- Added png icons to resolve https://pagure.io/copr/copr/issue/2039.

* Fri Mar 18 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.3.3-1
- Updated plugins to latest supported releases.

* Mon Jan 31 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.3.2-1
- Updated plugins to latest supported releases.

* Tue Jan 04 2022 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.3.1-1
- Updated plugins to latest supported releases.

* Sat Nov 13 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2.3-2
- Fixed issue with multilib on Fedora 35+.

* Mon Oct 25 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2.3-1
- Updated plugins to latest supported releases.

* Wed Sep 15 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2.2-1
- Updated plugins to latest supported releases.

* Fri Aug 27 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2.1-1
- Updated plugins to latest supported releases.

* Fri Jul 30 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2-3
- Fixed issues with native indexer.
- Removed more bundled trialware plugins.

* Thu Jul 29 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2-2
- Fixed issue with dependencies.

* Thu Jul 29 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.2-1
- Updated plugins to latest supported releases.

* Wed Jun 30 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.1.3-1
- Updated plugins to latest supported releases.
- Removed obsolete GitLab integration plugin.
- Added RPM SPEC File plugin.

* Thu Jun 03 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.1.2-2
- Fixed Rawhide build.

* Thu Jun 03 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.1.2-1
- Updated plugins to latest supported releases.

* Sat Apr 24 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.1.1-3
- Removed trialware plugin CodeWithMe.

* Sat Apr 24 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.1.1-2
- Allow simultaneous installation of Community and Professional editions.

* Sat Apr 24 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2021.1.1-1
- Updated plugins to latest supported releases.

* Mon Apr 05 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.3.5-2
- Marked plugins subpackage as arch-dependent.

* Mon Apr 05 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.3.5-1
- Updated plugins to latest supported releases.

* Sat Jan 30 2021 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.3.3-1
- Updated plugins to latest supported releases.

* Thu Dec 31 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.3.2-2
- Fixed issue with the plugins subpackage.

* Thu Dec 31 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.3.2-1
- Updated plugins to latest supported releases.

* Tue Dec 22 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.3.1-1
- Updated plugins to latest supported releases.

* Fri Nov 27 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.2.4-1
- Updated plugins to latest supported releases.

* Mon Oct 19 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.2.3-1
- Updated plugins to latest supported releases.

* Sun Sep 20 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.2.2-1
- Updated plugins to latest supported releases.

* Wed Sep 02 2020 Petr Hracek <phracek@redhat.com> - 2020.2.1-2
- Fix typo in pycharm-community.app.xml file

* Thu Aug 27 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.2.1-1
- Updated plugins to latest supported releases.

* Thu Jul 23 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.1.4-1
- Updated plugins to latest supported releases.

* Thu Jul 09 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.1.3-1
- Updated plugins to latest supported releases.

* Thu Jun 04 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.1.2-1
- Updated plugins to latest supported releases.

* Sun May 10 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.1.1-1
- Updated plugins to latest supported releases.

* Mon Apr 13 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2020.1-1
- Updated plugins to latest supported releases.

* Fri Mar 20 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2019.3.4-1
- Updated plugins to latest supported releases.

* Mon Mar 09 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2019.3.3-2
- Removed duplicates.

* Sun Feb 09 2020 Vitaly Zaitsev <vitaly@easycoding.org> - 2019.3.3-1
- Updated plugins to latest supported releases.
