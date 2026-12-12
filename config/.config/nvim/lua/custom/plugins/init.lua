return {
  {
    "akinsho/bufferline.nvim",
    version = "*",
    dependencies = "nvim-tree/nvim-web-devicons",
  },
  "ellisonleao/gruvbox.nvim",
  "mbbill/undotree",
  "tpope/vim-fugitive",
  "sindrets/diffview.nvim",
  {
    "carderne/pi-nvim",

    config = function()
      require "custom.pi"
    end,
  },
}
