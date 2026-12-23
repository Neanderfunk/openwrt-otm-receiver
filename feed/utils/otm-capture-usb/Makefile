include $(TOPDIR)/rules.mk

PKG_NAME:=otm-capture-usb
PKG_VERSION:=1.0
PKG_RELEASE:=1

include $(INCLUDE_DIR)/package.mk

define Package/otm-capture-usb
  SECTION:=utils
  CATEGORY:=Utilities
  TITLE:=Save received C-ITS frames as pcap on a USB stick (FAT)
  # nur Laufzeit-Abhaengigkeiten, fertig aus dem Release-Repo
  EXTRA_DEPENDS:=otm-bridge (>=0.20.0), kmod-usb-storage (>=5), kmod-fs-vfat (>=5), dosfstools (>=4)
  PKGARCH:=all
endef

define Package/otm-capture-usb/description
 otm-bridge collects frames in RAM; this package copies them to a USB stick
 every few minutes. The stick is mounted only while writing, files go to
 otm-capture/<day>/, the oldest are removed when the stick is full.
 Not part of the standard images.
endef

define Package/otm-capture-usb/conffiles
/etc/config/otm-capture
endef

define Build/Compile
endef

define Package/otm-capture-usb/install
	$(INSTALL_DIR) $(1)/usr/sbin $(1)/etc/config $(1)/etc/init.d
	$(INSTALL_BIN) ./files/otm-capture $(1)/usr/sbin/otm-capture
	$(INSTALL_BIN) ./files/otm-capture.init $(1)/etc/init.d/otm-capture
	$(INSTALL_CONF) ./files/otm-capture.config $(1)/etc/config/otm-capture
endef

$(eval $(call BuildPackage,otm-capture-usb))
